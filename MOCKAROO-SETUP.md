# Step 1 — Mockaroo setup (do this first, about 20–30 minutes)

Do this on your laptop, in your browser. No sign-in needed for free downloads.

## 1. Open Mockaroo
Go to https://www.mockaroo.com — click **"Create a Schema"** (or open the schema builder).

## 2. Add these 6 fields, exactly this way

| Field name | Type | Settings |
|---|---|---|
| CustomerID | Row Number | (leave as it is) |
| Name | Full Name | (leave as it is) |
| Age | Number | Min **18**, Max **70**, Decimals **0** |
| PurchaseAmount | Number | Min **10**, Max **5000**, Decimals **2** |
| Country | Country | (leave as it is) |
| Date | Date | (leave as it is) |

Delete any extra field Mockaroo adds by default, so there are only these 6.

## 3. Download settings (same every time)
- **Rows:** 1000
- **Format:** CSV
- Check **"Include header row"** is on.
- Click **Download Data**.

## 4. Download once
Download 1 file. Teacher said the dataset is 500–1,000 rows (Nov 30, 2026),
so one 1,000-row download is enough — do NOT download 10 times.
Save it as: `dataset.csv`
Put it in this folder: `capstone-project/data/raw/`

## 5. Send the file to Muse
Send the file here in chat. Muse will run the cleaning, enrichment and
checks on it.

## What NOT to do
- Do not use Python to make the data — the teacher said Mockaroo only.
- Do not change the field names or add extra columns.
- Do not worry if some rows look odd — cleaning (Step 3) handles missing
  values and duplicates, and the validation log proves it.
