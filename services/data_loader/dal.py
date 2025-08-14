import mysql.connector
from fastapi import FastAPI
import uvicorn
import password
def loader():
    conn = mysql.connector.connect(
      host="localhost",
      user="root",
      password=password.password,
      database="data"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM data")
    result = cursor.fetchall()
    data = {}
    for i in result:
        data[i[0]] = {'id': i[0],
                'first_name': i[1],
                'last_name': i[2]}
    return data
app = FastAPI()
@app.get("/")
async def root():
    data = loader()
    return data
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)