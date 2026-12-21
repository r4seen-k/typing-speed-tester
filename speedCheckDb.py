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
                    Accuracy INTEGER,
                    Mode TEXT
                )
                """
                
        self.cursor.execute(query)
        self.conn.commit()
        
    def create(self, wordCount, rawWpm, netWpm, accuracy, mode) -> None:
        try:
            query = "INSERT INTO speedCheckTable(Words, RawWPM, NetWPM, Accuracy, Mode) VALUES(?,?,?,?,?)"
            self.cursor.execute(query, (wordCount, rawWpm, netWpm, accuracy, mode))
            self.conn.commit()
            
        except sqlite3.Error as err:
            raise err
        
        
    def read(self, value, column) -> tuple:
        try:
            query = f"SELECT * FROM speedCheckTable WHERE ({column} = ?)"
            self.cursor.execute(query, (value,))
            return self.cursor.fetchone()
        
        except sqlite3.Error as err:
            raise err
        
    def readAll(self) -> list[str]:
            try:
                query = "SELECT * FROM speedCheckTable"
                self.cursor.execute(query)
                
                return self.cursor.fetchall()
            
            except sqlite3.Error as err:
                raise err
    
    def readAllConditional(self, column, val) -> list[str]:
            try:
                query = f"SELECT * FROM speedCheckTable WHERE {column} = '{val}'"
                self.cursor.execute(query)
                
                return self.cursor.fetchall()
            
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
                            Accuracy INTEGER,
                            Mode TEXT
                        )
                    """
                            
            self.cursor.execute(query)
            self.conn.commit()
            
        except sqlite3.Error as err:
            raise err
        
    def disconnect(self) -> None:
        self.conn.close()
        
    def calculateConditionalStats(self, mode) -> tuple:
        try:
            query = "SELECT Max(NetWPM), AVG(NetWPM), AVG(Accuracy), Count(*) FROM speedCheckTable WHERE (Mode = ?)"
            self.cursor.execute(query, (mode,))
            return self.cursor.fetchone()
        
        except sqlite3.Error as err:
            raise err
        
    def calculateStats(self) -> tuple:
            try:
                query = "SELECT Max(NetWPM), AVG(NetWPM), AVG(Accuracy), Count(*) FROM speedCheckTable"
                self.cursor.execute(query)
                return self.cursor.fetchone()
            
            except sqlite3.Error as err:
                raise err
            
    
    def calculateMAD(self, column) -> float:
        try:
            matchCol = {"Words": 1, "RawWPM": 2, "NetWPM": 3, "Accuracy": 4}
            
            query = f"SELECT AVG({column}) FROM speedCheckTable"
            self.cursor.execute(query)
            avg = self.cursor.fetchall()[0][0]
            
            totalDev = 0
            vals = self.readAll()
            for run in vals:
                totalDev += abs(avg - run[matchCol[column]])
                
            return round(totalDev / len(vals), 1)
    
        except sqlite3.Error as err:
            raise err
        
    def calculateConditionalMAD(self, column, mode) -> float:
            try:
                matchCol = {"Words": 1, "RawWPM": 2, "NetWPM": 3, "Accuracy": 4}
                
                query = f"SELECT AVG({column}) FROM speedCheckTable WHERE Mode = ?"
                self.cursor.execute(query, (mode,))
                avg = self.cursor.fetchone()[0]
                
                totalDev = 0
                vals = self.readAllConditional("Mode", mode)
                for run in vals:
                    totalDev += abs(avg - run[matchCol[column]])
                    
                return round(totalDev / len(vals), 1)
        
            except sqlite3.Error as err:
                raise err