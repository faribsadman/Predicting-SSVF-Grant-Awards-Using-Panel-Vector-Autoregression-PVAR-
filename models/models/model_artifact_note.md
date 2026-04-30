# Model Artifact Note

This GitHub submission keeps the `models/` folder lightweight and review-friendly.

Large binary model files such as `.pkl`, `.joblib`, or R workspace objects are not required for grading because the repository includes reproducible scripts that regenerate model outputs from the raw/processed data.

## Why no large binary model is required?

- Recruiters and instructors can inspect the methodology without downloading unnecessary binaries.
- The full modeling pipeline is reproducible from `src/`.
- PVAR results are better represented by coefficient tables, IRF outputs, and FEVD outputs rather than a black-box binary file.

## To regenerate all model outputs

```bash
python src/preprocessing.py
python src/generate_eda.py
python src/train_models.py
Rscript src/pvar_model.R
```

## If a serialized model is needed later

Add this to `src/train_models.py` after fitting the pipeline:

```python
import joblib
joblib.dump(pipe, "models/lagged_xgboost_pipeline.joblib")
```

Then update `.gitignore` if the file should not be committed.
