# Module 3 – MongoDB Practicals

## Notebook
- `Module3_MongoDB_Practicals.ipynb`

## Programs included
1. **Library Management System** – insert, display, update and delete book documents.
2. **Student Performance Analysis** – insert student records, find students with marks above 80, sort and count them.
3. **Dynamic E-Commerce Product Catalog** – query products by price, update price and stock, and count products.
4. **IoT Telemetry and Analytics** – store readings in time-based bucket documents, create a compound index and use aggregation to calculate average sensor readings.
5. **Multi-Document ACID Transactions** – update an asset and insert an audit log in one MongoDB transaction.

## Setup
The notebook installs `pymongo` and `certifi`. It prompts for a MongoDB Atlas connection string, username and password. Enter credentials interactively; do not commit credentials into the notebook or repository.

## Important notes
- The sample uses dedicated databases: `LibraryDB`, `CollegeDB`, `ECommerceDB`, `IoTDB` and `AssetManagementDB`.
- Some programs call `delete_many({})` to clear the sample collection before inserting demo records. Run only against these dedicated practice collections, not personal or production data.
- The ACID transaction program requires a MongoDB replica set or a compatible Atlas deployment. A standalone local MongoDB server does not support multi-document transactions.
