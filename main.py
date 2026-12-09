# --- GODOT REMOTE 3D BUILDER (NO EXTRA LIBRARY NEEDED) ---
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import urllib.request
import json
import os

latest_godot_code = ""

class GodotPrompt(BaseModel):
    prompt: str

@app.get("/builder", response_class=HTMLResponse)
async def godot_builder_ui():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Godot 3D AI Builder</title>
    </head>
    <body style="font-family:sans-serif; background:#121212; color:#fff; padding:20px; text-align:center;">
        <h2>Remote Godot 3D Builder</h2>
        <textarea id="p" rows="4" style="width:100%; font-size:16px; padding:12px; border-radius:8px; box-sizing:border-box;" placeholder="Type prompt: Create a green ground, a red car and 2 houses..."></textarea><br><br>
        <button onclick="send()" style="width:100%; padding:15px; font-size:18px; background:#28a745; color:white; border:none; border-radius:8px; font-weight:bold;">Build in Godot</button>
        <p id="st" style="margin-top:15px; color:#00ff88; font-weight:bold;"></p>
        <script>
        async function send() {
            let txt = document.getElementById('p').value;
            if(!txt) return;
            document.getElementById('st').innerText = "Generating 3D code... (5-15 sec)";
            try {
                let res = await fetch('/push_to_godot', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({prompt: txt})
                });
                let data = await res.json();
                document.getElementById('st').innerText = data.status;
            } catch(e) {
                document.getElementById('st').innerText = "Error: " + e;
            }
        }
        </script>
    </body>
    </html>
    """

@app.post("/push_to_godot")
async def push_to_godot(req: GodotPrompt):
    global latest_godot_code
    sys_msg = "Output ONLY raw Godot 4 GDScript extending EditorScript with func _run() -> void. Get var root = EditorInterface.get_edited_scene_root(). Use MeshInstance3D with BoxMesh/SphereMesh/CylinderMesh and StandardMaterial3D. Set node.owner = root on all nodes. No markdown backticks."
    port = os.getenv("PORT", "8000")
    key = os.getenv("MASTER_API_KEY", "ABHAY_MALHOTRA0079")
    
    url = f"http://127.0.0.1:{port}/v1/chat/completions"
    payload = json.dumps({
        "model": "gemini/gemini-3.5-flash-lite",
        "messages": [
            {"role": "system", "content": sys_msg},
            {"role": "user", "content": req.prompt}
        ]
    }).encode("utf-8")
    
    request = urllib.request.Request(
        url,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {key}"
        },
        method="POST"
    )
    
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            res_data = json.loads(response.read().decode("utf-8"))
            code = res_data["choices"][0]["message"]["content"]
            bt = chr(96) + chr(96) + chr(96)
            latest_godot_code = code.replace(bt + "gdscript", "").replace(bt, "").strip()
        return {"status": "Sent to Godot! Check your 3D screen in 3 seconds."}
    except Exception as e:
        return {"status": f"Error: {str(e)}"}

@app.get("/pull_godot_code")
async def pull_godot_code():
    global latest_godot_code
    temp = latest_godot_code
    latest_godot_code = ""
    return {"code": temp}
    
