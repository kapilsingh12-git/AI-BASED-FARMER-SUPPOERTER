document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('predictionForm');
    const result = document.getElementById('result');
    const error = document.getElementById('error');
    const loading = document.getElementById('loading');
    const soilTypeSelect = document.getElementById('soil_type');

    // Load soil types on page load
    loadSoilTypes();

    form.addEventListener('submit', function(e) {
        e.preventDefault();
        makePrediction();
    });

    function loadSoilTypes() {
        fetch('/api/soil-types')
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    const soilTypes = data.soil_types;
                    soilTypeSelect.innerHTML = '<option value="">Select soil type</option>';
                    soilTypes.forEach(soilType => {
                        const option = document.createElement('option');
                        option.value = soilType;
                        option.textContent = soilType.replace(/_/g, ' ').toUpperCase();
                        soilTypeSelect.appendChild(option);
                    });
                }
            })
            .catch(err => {
                console.error('Error loading soil types:', err);
                showError('Failed to load soil types. Please refresh the page.');
            });
    }

    function makePrediction() {
        // Hide previous results
        result.style.display = 'none';
        error.style.display = 'none';
        loading.style.display = 'block';

        // Collect form data
        const formData = {
            nitrogen: parseFloat(document.getElementById('nitrogen').value),
            phosphorus: parseFloat(document.getElementById('phosphorus').value),
            potassium: parseFloat(document.getElementById('potassium').value),
            temperature: parseFloat(document.getElementById('temperature').value),
            humidity: parseFloat(document.getElementById('humidity').value),
            ph: parseFloat(document.getElementById('ph').value),
            rainfall: parseFloat(document.getElementById('rainfall').value),
            soil_type: document.getElementById('soil_type').value
        };

        // Validate soil type selection
        if (!formData.soil_type) {
            loading.style.display = 'none';
            showError('Please select a soil type');
            return;
        }

        // Make API call
        fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        })
        .then(response => response.json())
        .then(data => {
            loading.style.display = 'none';
            if (data.success) {
                showResult(data.crop, data.message);
            } else {
                showError(data.error || 'Failed to get prediction');
            }
        })
        .catch(err => {
            loading.style.display = 'none';
            console.error('Error:', err);
            showError('An error occurred while processing your request. Please try again.');
        });
    }

    function showResult(crop, message) {
        document.getElementById('cropName').textContent = crop.toUpperCase();
        document.getElementById('cropMessage').textContent = message;
        result.style.display = 'block';
        result.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    function showError(errorMessage) {
        error.textContent = errorMessage;
        error.style.display = 'block';
        error.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
});
