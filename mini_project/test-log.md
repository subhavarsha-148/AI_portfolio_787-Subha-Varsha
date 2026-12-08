
# Inventory Reorder Advisor - Test Log

## Test Environment
- Application: Inventory Reorder Advisor
- Framework: Streamlit
- Data processing: Pandas
- AI service: Groq

## Test Results

| Test No. | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Product with zero sales and positive stock (SKU001) | No reorder required | needs_reorder = False | PASS |
| 2 | Product with negative stock (SKU002) | Reorder required | needs_reorder = True | PASS |

## Test Details

### Test 1: SKU001
- Stock on hand: 189
- Average daily sales: 0
- Result: No reorder required
- Status: PASS

### Test 2: SKU002
- Stock on hand: -5
- Average daily sales: 7.9
- Lead time: 2 days
- Days of stock left: -0.63
- Reorder quantity: 21
- Result: Reorder required
- Status: PASS

## Pending Tests
- CSV upload validation
- Missing required columns
- Empty CSV file
- Invalid numeric values
- Supplier-wise grouping
- Reorder quantity calculation
- Reorder cost calculation
- AI email generation
| 3 | CSV with missing required columns | Display missing-column error | Missing columns detected | PASS |
### Test 3: Missing Required Columns
- Uploaded: invalid_inventory.csv
- Missing columns: supplier, lead_time_days, unit_cost
- Result: Application displayed the missing-columns error
- Status: PASS
| 4 | Invalid numeric value (abc) | Display validation error | Invalid numeric value detected | PASS |
### Test 4: Invalid Numeric Value
- Uploaded: invalid_values.csv
- Invalid value: abc in stock_on_hand
- Result: Application displayed the validation error
- Status: PASS
| 5 | Supplier-wise grouping | Each supplier appears once with correct totals | Summary displayed correctly | PASS |
### Test 5: Supplier-wise Grouping
- Uploaded: inventory.csv
- Result: Supplier-wise reorder summary displayed correctly
- Status: PASS
| Test No. | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 6 | Reorder quantity calculation (SKU002) | 21 units | 21 units | PASS |
| 7 | Reorder cost calculation (SKU002) | Unit cost × 21 | Correctly calculated | PASS |
| 8 | Groq API connection | Successful connection | Groq connection successful | PASS |
| 9 | AI supplier email generation | Professional email generated | Email generated successfully | PASS |
| 10 | Supplier email separation | Separate emails for each supplier | Correct supplier names in both emails | PASS |