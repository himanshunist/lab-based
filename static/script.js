async function analyzeNews() {
    const text = document.getElementById('newsInput').value;
    const btn = document.getElementById('analyzeBtn');
    const resultSection = document.getElementById('resultSection');

    if (!text.trim()) {
        alert("Please enter some text to analyze.");
        return;
    }

    // Loading State
    btn.disabled = true;
    btn.querySelector('.btn-text').textContent = 'Analyzing...';
    resultSection.classList.add('hidden');

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text: text })
        });

        const data = await response.json();

        if (data.error) {
            alert(data.error);
            return;
        }

        displayResult(data);

    } catch (error) {
        console.error('Error:', error);
        alert("An error occurred while analyzing the text.");
    } finally {
        btn.disabled = false;
        btn.querySelector('.btn-text').textContent = 'Detect Authenticity';
    }
}

function displayResult(data) {
    const resultSection = document.getElementById('resultSection');
    const verdictTitle = document.getElementById('verdictTitle');
    const circle = document.querySelector('.circle');
    const percentageText = document.querySelector('.percentage');
    const explanationTags = document.getElementById('explanationTags');

    resultSection.classList.remove('hidden');

    // Update Verdict
    verdictTitle.textContent = data.label === 'Real' ? 'Likely Authentic' : 'Likely Fake';
    verdictTitle.className = data.label === 'Real' ? 'real' : 'fake';

    // Update Score Circle
    const score = parseFloat(data.confidence); // 0-100 string
    // SVG stroke-dasharray="current, 100"
    // But we want it to animate to the value.
    // The CSS animation handles 0->val, let's set the final state
    // We can just update the stroke-dasharray in JS for simplicity or use styles

    // Reset animation
    circle.style.animation = 'none';
    circle.offsetHeight; /* trigger reflow */
    circle.style.animation = 'progress 1s ease-out forwards';

    // Determine color
    const color = data.label === 'Real' ? '#10b981' : '#ef4444';
    circle.style.stroke = color;

    // Set final dasharray via style for the animation to end at
    // The keyframes in CSS go from 0 to something, but we need to set the specific values dynamically
    // Actually easier to just transition stroke-dasharray
    // Let's modify the css logic a bit or just use inline styles
    setTimeout(() => {
        circle.style.strokeDasharray = `${score}, 100`;
    }, 50);

    percentageText.textContent = `${Math.round(score)}%`;

    // Update Explanations
    explanationTags.innerHTML = '';
    data.explanation.forEach(([word, weight]) => {
        const tag = document.createElement('div');
        tag.className = `tag ${weight > 0 ? 'positive' : 'negative'}`; // Weight direction depends on mapping
        // In this binary classification:
        // By default, if class 1 is "Real", positive weight supports "Real". 
        // If class 0 is "Fake", negative weight supports "Fake".
        // Let's just color code: 
        // If the weight pushes towards the PREDICTED label, highlight it accordignly.
        // For simplicity: unique colors.

        tag.textContent = `${word} (${weight.toFixed(2)})`;
        explanationTags.appendChild(tag);
    });
}
