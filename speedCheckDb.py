import sqlite3

class SpeedCheckDb:
    def __init__(self) -> None:
        self.conn = sqlite3.connect('SpeedCheckDb.sqlite')
        self.cursor = self.conn.cursor()
        
        query = """
                CREATE TABLE IF NOT EXISTS speedCheckTable(
                    ID INTEGER PRIMARY KEY AUTOINCREMENT,
                    Words INTEGER,
                    RawWPM INTEGER,
                    NetWPM INTEGER,
                    Accuracy INTEGER
                )
                """
                
        self.cursor.execute(query)
        self.conn.commit()
        
    def create(self, wordCount, rawWpm, netWpm, accuracy) -> None:
        try:
            query = "INSERT INTO speedCheckTable(Words, RawWPM, NetWPM, Accuracy) VALUES(?,?,?,?)"
            self.cursor.execute(query, (wordCount, rawWpm, netWpm, accuracy))
            self.conn.commit()
            
        except sqlite3.Error as err:
            raise err
        
        
    def read(self, id) -> tuple | None:
        try:
            query = "SELECT * FROM speedCheckTable WHERE (ID = ?)"
            self.cursor.execute(query, (id,))
            return self.cursor.fetchone()
        
        except sqlite3.Error as err:
            raise err
        
    def readAll(self) -> list[str] | None:
            try:
                query = "SELECT * FROM speedCheckTable"
                self.cursor.execute(query)
                
                history = self.cursor.fetchall()
                
                toString = []
                
                for run in history:
                    elements = ["ID: ", ", Words: ", ", Raw WPM: ", ", Net WPM: ", ", Accuracy: "]
                    toStringRun = ""
                    
                    for index, value in enumerate(run):
                        toStringRun += elements[index]
                        toStringRun += str(value)
                        
                    toString.append(toStringRun)
                
                return toString
            
            except sqlite3.Error as err:
                raise err
            
    def update(self, id, value, column) -> None:
        try:
            query = f"UPDATE speedCheckTable SET {column} = {value} WHERE ID = {id}"
            self.cursor.execute(query)
            self.conn.commit()
            
        except sqlite3.Error as err:
            raise err
        
    def delete(self, id) -> None:
        try:
            query = "DELETE from speedCheckTable WHERE ID = ?"
            self.cursor.execute(query, (id,))
            self.conn.commit()
            
        except sqlite3.Error as err:
            raise err
        
    def drop(self) -> None:
        try:            
            query = "DROP TABLE speedCheckTable"
            self.cursor.execute(query)
            self.conn.commit()
            
            query = """
                        CREATE TABLE IF NOT EXISTS speedCheckTable(
                            ID INTEGER PRIMARY KEY AUTOINCREMENT,
                            Words INTEGER,
                            RawWPM INTEGER,
                            NetWPM INTEGER,
                            Accuracy INTEGER
                        )
                    """
                            
            self.cursor.execute(query)
            self.conn.commit()
            
        except sqlite3.Error as err:
            raise err
        
    def disconnect(self) -> None:
        self.conn.close()