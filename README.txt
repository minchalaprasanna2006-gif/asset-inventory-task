ASSET INVENTORY PROJECT

1. Project Overview
This project creates an asset register from fictional practice data.
The purpose is to identify unique assets and summarize their services
and total event counts.

2. Tools Used
- Kali Linux
- Python 3
- CSV files
- Linux terminal commands

3. Input Files
- practice-data.csv
- data-dictionary.csv
- validation-template.csv

4. Output File
- asset-register.csv

5. Methodology
- Read the supplied CSV data using Python.
- Identify unique asset IDs.
- Group services for each asset.
- Count the total events for each asset.
- Export the results into asset-register.csv.

6. Assumptions
- All supplied records are fictional practice data.
- Owner information was not supplied, so it is recorded as
  "Not provided".
- Only LAB-01, LAB-02 and LAB-03 are accepted asset IDs.

7. Validation
- T01: Normal input - PASS
- T02: Empty input - PASS
- T03: Invalid asset ID - PASS

8. Limitations
- Owner details are unavailable.
- The project uses synthetic practice data only.
- The validation tests are separate checks and are not
  integrated into the asset inventory script.

9. Conclusion
The project successfully generated an asset register containing
3 unique assets from 24 input records.
