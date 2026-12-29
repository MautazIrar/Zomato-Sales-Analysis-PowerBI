# Original data and public-safe aggregate outputs

All five original CSVs were supplied by the project author and inspected locally. Together they total approximately 142 MB.

| File | Rows | Columns | Role |
| --- | ---: | ---: | --- |
| orders.csv | 150,281 | 7 | Order-row facts |
| users.csv | 100,000 | 12 | Customer attributes |
| restaurant.csv | 148,541 | 12 | Restaurant dimension |
| food.csv | 371,561 | 4 | Food item reference |
| menu.csv | 1,179,936 | 6 | Restaurant-food menu reference |

**The raw CSVs are deliberately excluded from this repository.** In particular, users.csv includes names, email addresses and password fields; never publish the original file. Dataset redistribution rights are unverified. Restaurant records also include license numbers, addresses and links. Keep all originals private, review permissions and remove unnecessary sensitive fields before any publication.

The [aggregates](aggregates/) are newly generated validation outputs from original files, not the original dashboard's export. They contain no individual customer records. Verify sharing permission even for derivatives before publishing.

### Reproduce locally

Use Python 3 and pandas. Place the five authorized CSVs in a private local directory and run from the repository root:

```sh
python -m pip install -r analysis/requirements.txt
python analysis/validate.py --data-dir /path/to/private/csvs
```

The script reads only required columns and never reads customer names, emails or passwords. It writes aggregate results only. Raw CSVs placed in data/raw/ are ignored by Git. Do not assume .gitignore can remove files already committed.

See [actual source schema](../documentation/Data_Dictionary.md) and [validation findings](../documentation/Source_Data_Validation.md).
