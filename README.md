
# Relation-Specific Data Files

## Directory Structure
```
Data/
├── relation_specific_train/
│   ├── Association.csv
│   ├── Positive_Correlation.csv
│   ├── Bind.csv
│   ├── Negative_Correlation.csv
│   ├── Comparison.csv
│   ├── Conversion.csv
│   ├── Cotreatment.csv
│   ├── Drug_Interaction.csv
│   └── train_summary.csv
└── relation_specific_test/
    ├── Association.csv
    ├── Positive_Correlation.csv
    ├── Bind.csv
    ├── Negative_Correlation.csv
    ├── Comparison.csv
    ├── Conversion.csv
    ├── Cotreatment.csv
    ├── Drug_Interaction.csv
    └── test_summary.csv
```

> Note: The files `train_preprocessed.csv` and `test_preprocessed.csv` (located at the top-level of this Data folder) are produced by running `preprocess.py`. These preprocessed CSVs are then used downstream to create the relation-specific CSVs found in `relation_specific_train/` and `relation_specific_test/`, and for the experiments and summaries described below.

## Usage in Experiments

### Loading relation-specific data:
```python
import pandas as pd

# Load all train relation data
train_relation_data = {}
relations = ['Association', 'Positive_Correlation', 'Bind', 'Negative_Correlation', 
             'Comparison', 'Conversion', 'Cotreatment', 'Drug_Interaction']

for relation in relations:
    filepath = f'../Data/relation_specific_train/{relation}.csv'
    train_relation_data[relation] = pd.read_csv(filepath)

# Load specific relation
association_train = pd.read_csv('../Data/relation_specific_train/Association.csv')
```

### Ensuring train/test separation:
```python
# Get test doc_ids to avoid leakage
test_df = pd.read_csv('../Data/test_preprocessed.csv')
test_doc_ids = set(test_df['doc_id'].values)

# Filter train examples to exclude test documents
safe_examples = train_relation_data['Association'][
    ~train_relation_data['Association']['doc_id'].isin(test_doc_ids)
]
```

## File Contents
Each relation-specific CSV contains the same columns as the original datasets:
- doc_id
- passage_text
- entity1_text, entity1_type
- entity2_text, entity2_type
- relation_type
- And any other columns from the original data

## Summary Files
- `train_summary.csv` and `test_summary.csv` contain statistics for each relation type
- Useful for understanding data distribution and planning experiments
