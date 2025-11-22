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
├── db_connector.egg-info    <- Distribution's Metada   
├── dist                     <- Contains distributions files (.tar.gz)
├── src/                     <- code sources
│    ├── db-connector/       <- packaged code
│    │   ├── __init__.py     <- Configuration file for recognizing the folder as a module
│    └────── connector.py    <- python code
├── test/                    <- test folder 
│   ├── .env                 <- enviroment configuration 
│   └── test_connector.py    <- test notebook
├── LICENSE                  <- license example
├── README.md                <- General repository documentation 
├── MANIFEST.in              <- File to include non python files  
├── pyproject.toml           <- setup file
├── setup.cfg                <- setup file
├── setup.py                 <- setup file
└── test.yml                 <- enviroment for testing or packing code
```

---------------------------------------------------------------------

INSTALLATION
------------
    # You can install it using pip with the proper python enviroment activate and the artifact from this repository:
        git clone https://github.com/yourusername/mysql-connector-pyodbc.git
        cd ./dist/db-connector    
        pip install db-connector.tar.gz

    # Ypu can also install it using the pip command: 
        pip install git+https://github.com/braulioceb/db_connector@db-connector-v2

---------------------------------------------------------------------

USAGE EXAMPLE
-------------

We can use the notebook 'test/test_connector.ipynb' to test the connection code trough .env file. In that notebook we can also find a guide to use the package.

---------------------------------------------------------------------

RUNNING TESTS
-------------

We can use the notebook 'test/test_connector.ipynb' to test the connection code trough .env file. The .env file contains the connection info.

---------------------------------------------------------------------

REQUIREMENTS
------------
- Python 3.11+
- pyodbc
- pandas
- python-dotenv
- MySQL 
- ODBC driver installed on your system
- build
- jupyter lab
---------------------------------------------------------------------

DEVELOPMENT SETUP
-----------------
For packing:
    
    # you need to install build library and run: 

        python -m build 
    
    # together with the corresponding distribution's details:
    
        pyproyect.toml
        setup.py
        setup.cfg


For local development:

    # Create virtual environment
    
    python -m venv venv
    source venv/bin/activate   (On Windows: venv\Scripts\activate)

    # Install dependencies
    
    pip install -r test.yml

with the local enviroment you can prove the library distribution.

---------------------------------------------------------------------

LICENSE
-------

See the LICENSE file for details.

---------------------------------------------------------------------

AUTHOR
------
Author: Braulio Ceballos 

Email: example@example.com

GitHub: https://github.com/braulioceb/db_connector 