from fastapi import FastAPI
app=FastAPI(title='c25-1basher')
@app.get('/api/health')
def h(): return {'status':'ok','node':'c25-1basher'}
