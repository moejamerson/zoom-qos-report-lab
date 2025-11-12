from fastapi import FastAPI, Request
app = FastAPI()

@app.post("/zoom/qss")
async def zoom_qss(request: Request):
    payload = await request.json()
    # TODO: validate Zoom signature, handle 'summary' events, persist metrics
    print("[QSS] event received:", payload.get("event",""), "records:", len(payload.get("payload",{}).get("records",[])))
    return {"received": True}
