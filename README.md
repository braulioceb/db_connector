Connector ODBC
======================

A lightweight Python connector for MySQL databases using pyodbc for connection
management and cursor-based queries. The project is packaged for distribution
via pip using setuptools.

---------------------------------------------------------------------

FEATURES
--------
- Simple connection to MySQL using pyodbc
- Cursor-based query execution 
- Automatic dataframe load in MySQL
- Easy configuration and reuse
- Ready for packaging and distribution (pip install)

---------------------------------------------------------------------

PROJECT STRUCTURE
-----------------
```
db-connector/
├── src/
│    ├── db-connector/
│    │   ├── __init__.py
│    └────── connector.py
├── test/
│   ├── .env
│   └── test_connector.py
├── LICENSE
├── README.md
├── MANIFEST.in
├── pyproject.toml
├── setup.cfg
├── setup.py
└── test.yml

---------------------------------------------------------------------

INSTALLATION
------------
You can install it using pip and the artifact:
    git clone https://github.com/yourusername/mysql-connector-pyodbc.git
    cd ./dist/db-connector
    pip install db-connector.tar.gz

---------------------------------------------------------------------

USAGE EXAMPLE
-------------

We can use the notebook 'test/test_connector.ipynb' to test the connection code trough .env file. In that notebook we can also find a guide to use the package.

---------------------------------------------------------------------

RUNNING TESTS
-------------

We can use the notebook 'test/test_connector.ipynb' to test the connection code trough .env file.

---------------------------------------------------------------------

REQUIREMENTS
------------
- Python 3.11+
- pyodbc
- pandas
- python-dotenv
- MySQL 
- ODBC driver installed on your system

---------------------------------------------------------------------

DEVELOPMENT SETUP
-----------------
For local development:

    # Create virtual environment
    python -m venv venv
    source venv/bin/activate   (On Windows: venv\Scripts\activate)

    # Install dependencies
    pip install -r test.yml

---------------------------------------------------------------------

LICENSE
-------

See the LICENSE file for details.

---------------------------------------------------------------------

AUTHOR
------
Your Braulio Ceballos
Email: example@example.com
GitHub: https://github.com/braulioceb/db_connector

# C:/Users/braul/Documents/miniproyecto/connector_example/env/connector/scripts/activate