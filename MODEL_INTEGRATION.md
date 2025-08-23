# YOLO Model Integration Guide

## Overview
This document explains how the YOLO (You Only Look Once) model has been integrated into the EcoSort AI application for waste classification.

## Model Location
The YOLO model file (`best.pt`) is located at:
```
app/model/best.pt
```

## Integration Details

### 1. Model Loading (`app/utils/model.py`)
- **Function**: `load_model()`
- **Purpose**: Loads the YOLO model from the specified path
- **Path**: Automatically resolves to `app/model/best.pt`
- **Error Handling**: Raises `FileNotFoundError` if model file is missing

### 2. Classification Function (`app/utils/model.py`)
- **Function**: `classify_image(model_path, image_path)`
- **Purpose**: Classifies image and returns the actual class name from the model
- **Based on**: User's working code that provides correct class names
- **Returns**: String with the predicted class name

### 3. Prediction Function (`app/utils/model.py`)
- **Function**: `predict_waste(image_path)`
- **Purpose**: Performs waste classification on uploaded images
- **Returns**: Dictionary with classification results including:
  - `category`: Predicted waste type (actual class name from model)
  - `confidence`: Model confidence score (0-1)
  - `class_id`: Numeric class identifier
  - `success`: Boolean indicating if prediction was successful

### 4. Class Names
The model returns the actual class names as defined in your training data. The system automatically uses whatever class names your model was trained on, so no manual mapping is required.

### 5. Fallback System
If the model fails to load or predict, the system falls back to:
- Random classification from predefined waste types
- Default confidence score of 0.5
- Warning indicator in the UI

## Usage

### Running the Application
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the Flask application:
   ```bash
   python run.py
   ```

3. Navigate to the upload page and test with waste images

### Testing the Model
Run the test script to verify model integration:
```bash
python test_model.py
```

## Configuration

### Model Path
The model path is automatically resolved in `app/utils/model.py`:
```python
model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'model', 'best.pt')
```

### Classification Approach
The integration uses your specific classification approach:
```python
def classify_image(model_path: str, image_path: str) -> str:
    model = YOLO(model_path)
    results = model(image_path)
    probs = results[0].probs
    class_id = int(probs.top1)
    class_name = model.names[class_id]
    return class_name
```

## Troubleshooting

### Common Issues

1. **Model File Not Found**
   - Ensure `best.pt` is in the `app/model/` directory
   - Check file permissions

2. **CUDA/GPU Issues**
   - The model will automatically use CPU if GPU is not available
   - No additional configuration needed

3. **Memory Issues**
   - The model is loaded once and reused for all predictions
   - Large images may cause memory issues

### Error Handling
- Model loading errors are caught and logged
- Prediction errors fall back to random classification
- UI shows "Fallback Mode" indicator when using fallback

## Performance Considerations

### Model Loading
- Model is loaded once when first accessed
- Subsequent predictions use the cached model instance
- Loading time: ~2-5 seconds on first access

### Prediction Speed
- Typical prediction time: 0.5-2 seconds per image
- Depends on image size and hardware

### Memory Usage
- Model size: Varies based on your `best.pt` file
- Runtime memory: ~500MB-2GB depending on model size

## Future Enhancements

### Potential Improvements
1. **Model Optimization**: Convert to ONNX for faster inference
2. **Batch Processing**: Handle multiple images simultaneously
3. **Model Versioning**: Support for multiple model versions
4. **Confidence Thresholds**: Configurable minimum confidence levels

### Monitoring
- Add logging for model performance metrics
- Track prediction accuracy over time
- Monitor model loading times

## Support
For issues with the model integration:
1. Check the test script output
2. Verify model file exists and is valid
3. Check console logs for error messages
4. Ensure all dependencies are installed correctly
