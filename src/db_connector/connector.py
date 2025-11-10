from dotenv import dotenv_values
import pyodbc
import getpass 
import pandas as pd 
import numpy as np 
import os

class Connector:
    def __init__(self, path_env):
        self.path_env = path_env
        self.config = dotenv_values(self.path_env)
        self.driver = self.config['DRIVER']
        self.server = self.config['SERVER']
        self.database = self.config['DATABASE']
        self.user = self.config['USER']
        self.port = self.config['PORT']
        self.pwd = None
        self.data_infile = 1
        self.conx = None
        self.is_connected = False
        self.request_pwd()
        self.open_connection()

    def request_pwd(self):
        '''This function validates the password for the database.'''
        pwd1 = getpass.getpass(f"User {self.user}, insert your password to the database:")
        pwd2 = getpass.getpass(f'User {self.user}, confir yout password to the database:')
        if pwd1 == '' or pwd2 == '':
            raise ValueError('Password should not be empty.') 

        if pwd1 == pwd2:
            self.pwd = pwd1 
        else:
            raise ValueError('Passwords do not matach. Please try again.')

    def open_connection(self): 
        '''This function let us establish a connection to the database.'''
        try: 
            connection_string = f'DRIVER={{{self.driver}}};' \
                                f'SERVER={self.server};' \
                                f'PORT={self.port};' \
                                f'DATABASE={self.database};' \
                                f'UID={self.user};' \
                                f'PWD={self.pwd};' \
                                f'ENABLE_LOCAL_INFILE={self.data_infile}'
            connection = pyodbc.connect(connection_string)
            print('connection succefully created')
            self.conn = connection
            self.is_connected = True
            return self.conn
        except Exception as e:
            print(f'something get Error while conecting to tha database: {e}')
    
    def close_connection(self):
        '''This functions close the connection to the database and control de global tracking of the connection state.'''
        if self.conn:
            self.conn.close()
            self.is_connected = False
            self.conn = None
            return 'Connection closed'
        else:
            return 'No active connection to close'
    
    def get_connection(self):
        '''Return the connection to the database.'''
        return self.conn
            
            
class ConnectionManager: 
    def __init__(self, path_env):
        self.connector = Connector(path_env) 
    
    
    def execute(self, query):
        '''Generic function to execute a query.'''

        conn = self.connector.get_connection()

        if not conn: 
            conn = self.connector.open_connection()
        
        try:
            cursor = conn.cursor()
            cursor.execute(query)
            cursor.commit()
            return {
                'status': 'success', 
                'info' : 'Sucessful execution', 
                'query': f'{query}'} 
        except Exception as e:
            return {
                'status': 'error', 
                'error' : f'{e}', 
                'query': f'{query}'
            }
        finally:
            cursor.close()
            self.connector.close_connection()
    
    def get_df(self, query):
        '''Generic function to execute a query.'''

        conn = self.connector.get_connection()

        if not conn: 
            conn = self.connector.open_connection()
        
        try:
            cursor = conn.cursor()
            cursor.execute(query)
            cursor.commit()
            columns = [column[0] for column in cursor.description]
            results = cursor.fetchall()
            df = pd.DataFrame(np.array(results), columns=columns)
            return {
                'status': 'success', 
                'data' : df, 
                'info' : 'Sucessful execution', 
                'query': f'{query}'} 
        except Exception as e:
            return {
                'status': 'error', 
                'data' : None, 
                'error' : f'{e}', 
                'query': f'{query}'
            }
        finally:
            cursor.close()
            self.connector.close_connection()

    def load_df(self, df, path, schema, table, sep=',', backup=True):
        '''Allow to load a dataframe in Mysql through a csv file that can be save. This code ignore the first line of the csv file to be load.'''

        conn = self.connector.get_connection()
        warnings = []

        if not conn: 
            conn = self.connector.open_connection()
        
        if df.empty:
            return {'status': 'error', 'info': 'DataFrame is empty.'}
    
        try:
            conn = self.connector.get_connection()
            df.to_csv(path, index=False)

            query_load = f"""LOAD DATA LOCAL INFILE '{path}'
                INTO TABLE {schema}.{table}
                FIELDS TERMINATED BY '{sep}'
                LINES TERMINATED BY '\n'
                IGNORE 1 LINES;"""
            cursor = conn.cursor()
            cursor.execute(query_load)
            # warnings 
            cursor.execute("SHOW WARNINGS;")
            warnings = cursor.fetchall()
            for w in warnings:
                warnings.append(w)
            if len(warnings > 0):
                print('check warnings')
            
            cursor.commit()
            
            # backup
            if backup == False:
                try:
                    os.remove(path)
                    return {
                        'status':'success',
                        'info': f'The info was successfully loaded in the table: {schema}.{table}. The file: {path} was remove.',
                        'query': query_load,
                        'warning': warnings
                    }
                except Exception as e:
                    return {
                        'status':'error',
                        'info': f'Error while cleaning the info: {path}',
                        'error': f'{e}',
                        'warning': warnings
                    }
            return {
                'status':'success',
                'info': f'Info load in table {schema}.{table}',
                'error': None,
                'warning': warnings,
                'file': path if backup else None
            }
        except Exception as e:
            return {
                'status':'error',
                'info': f'Error while loading the info in the table: {schema}.{table}',
                'error': f'{e}',
                'warning': warnings,
                'file': path if backup else None
            }