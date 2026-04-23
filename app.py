from flask import Flask, request, redirect, url_for
import threading
import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src" / "travel_planner"))
from crew import TravelPlannerCrew

app = Flask(__name__)

# Global state
state = {"status": "idle", "step": 0, "result": "", "error": ""}


# ═══════════════════════════════════════
#   HOME PAGE — Input Form
# ═══════════════════════════════════════
@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>AI Travel Planner</title>
        <style>
            * { margin:0; padding:0; box-sizing:border-box; }
            body {
                font-family: 'Segoe UI', sans-serif;
                background: linear-gradient(135deg, #667eea, #764ba2);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            .card {
                background: white;
                border-radius: 20px;
                padding: 50px;
                width: 100%;
                max-width: 550px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            }
            .header { text-align:center; margin-bottom:35px; }
            .header .emoji { font-size:60px; }
            .header h1 { font-size:28px; color:#333; margin-top:10px; }
            .header p { color:#888; margin-top:8px; }
            .agents {
                display:flex;
                justify-content:center;
                gap:15px;
                margin-bottom:30px;
            }
            .agent {
                text-align:center;
                background:#f8f9ff;
                border-radius:12px;
                padding:12px 16px;
                font-size:13px;
                color:#666;
                border:1px solid #e8e8ff;
            }
            .agent .icon { font-size:24px; }
            label {
                display:block;
                font-weight:600;
                color:#444;
                margin-bottom:8px;
                font-size:14px;
            }
            input, select {
                width:100%;
                padding:14px 18px;
                border:2px solid #e8e8e8;
                border-radius:12px;
                font-size:15px;
                margin-bottom:20px;
                outline:none;
                color:#333;
                transition: border-color 0.3s;
            }
            input:focus, select:focus { border-color:#667eea; }
            button {
                width:100%;
                padding:16px;
                background:linear-gradient(135deg,#667eea,#764ba2);
                color:white;
                border:none;
                border-radius:12px;
                font-size:17px;
                font-weight:600;
                cursor:pointer;
                transition: transform 0.2s;
            }
            button:hover { transform:translateY(-2px); }
        </style>
    </head>
    <body>
        <div class="card">
            <div class="header">
                <div class="emoji">✈️</div>
                <h1>AI Travel Planner</h1>
                <p>Powered by CrewAI Multi-Agent System</p>
            </div>
            <div class="agents">
                <div class="agent">
                    <div class="icon">🔍</div>
                    <div>Researcher</div>
                </div>
                <div class="agent">
                    <div class="icon">🗓️</div>
                    <div>Planner</div>
                </div>
                <div class="agent">
                    <div class="icon">🎨</div>
                    <div>HTML Writer</div>
                </div>
            </div>
            <form action="/plan" method="POST">
                <label>📍 Destination</label>
                <input type="text" name="destination"
                    placeholder="e.g. Istanbul, Turkey" required/>

                <label>📅 Number of Days</label>
                <input type="number" name="days"
                    placeholder="e.g. 3" min="1" max="14" required/>

                <label>💰 Budget Level</label>
                <select name="budget">
                    <option value="low budget">💵 Low Budget</option>
                    <option value="moderate" selected>💳 Moderate</option>
                    <option value="luxury">💎 Luxury</option>
                </select>

                <button type="submit">🚀 Generate My Travel Plan</button>
            </form>
        </div>
    </body>
    </html>
    """


# ═══════════════════════════════════════
#   PLAN ROUTE — Start CrewAI
# ═══════════════════════════════════════
@app.route("/plan", methods=["POST"])
def plan():
    destination = request.form.get("destination")
    days = request.form.get("days")
    budget = request.form.get("budget")

    # Reset state
    state["status"] = "running"
    state["step"] = 0
    state["result"] = ""
    state["error"] = ""

    # Run CrewAI in background thread
    def run_crew():
        try:
            inputs = {
                "destination": destination,
                "days": days,
                "budget": budget,
            }
            state["step"] = 0  # Researcher
            result = TravelPlannerCrew().crew().kickoff(inputs=inputs)
            state["step"] = 3
            state["status"] = "done"

            # Clean HTML output
            raw = str(result)
            if "```html" in raw:
                raw = raw.split("```html")[1].split("```")[0].strip()
            state["result"] = raw

        except Exception as e:
            state["status"] = "error"
            state["error"] = str(e)

    thread = threading.Thread(target=run_crew)
    thread.daemon = True
    thread.start()

    # Show loading page
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Generating Plan...</title>
        <style>
            * {{ margin:0; padding:0; box-sizing:border-box; }}
            body {{
                font-family: 'Segoe UI', sans-serif;
                background: linear-gradient(135deg, #667eea, #764ba2);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }}
            .card {{
                background: white;
                border-radius: 20px;
                padding: 50px;
                width: 100%;
                max-width: 550px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                text-align: center;
            }}
            .spinner {{
                width: 70px; height: 70px;
                border: 6px solid #f0f0f0;
                border-top: 6px solid #667eea;
                border-radius: 50%;
                animation: spin 1s linear infinite;
                margin: 0 auto 30px;
            }}
            @keyframes spin {{
                0% {{ transform: rotate(0deg); }}
                100% {{ transform: rotate(360deg); }}
            }}
            h1 {{ font-size:24px; color:#333; margin-bottom:10px; }}
            .destination {{
                font-size:28px; font-weight:700;
                color:#667eea; margin-bottom:30px;
            }}
            .step {{
                display:flex; align-items:center; gap:15px;
                padding:14px 18px; border-radius:12px;
                margin-bottom:10px; font-size:15px;
                background:#f8f9ff; color:#888;
                border:2px solid #f0f0f0;
                text-align:left;
            }}
            .note {{ color:#aaa; font-size:13px; margin-top:20px; }}
            .progress-bar {{
                width:100%; height:6px;
                background:#f0f0f0; border-radius:3px;
                margin-top:25px; overflow:hidden;
            }}
            .progress-fill {{
                height:100%;
                background:linear-gradient(90deg,#667eea,#764ba2);
                border-radius:3px;
                animation: progress 180s linear forwards;
            }}
            @keyframes progress {{
                0% {{ width:0%; }}
                100% {{ width:95%; }}
            }}
        </style>
        <script>
            function checkStatus() {{
                fetch('/status')
                    .then(r => r.json())
                    .then(data => {{
                        if (data.status === 'done') {{
                            window.location.href = '/result';
                        }} else if (data.status === 'error') {{
                            window.location.href = '/error_page';
                        }} else {{
                            setTimeout(checkStatus, 3000);
                        }}
                    }})
                    .catch(() => setTimeout(checkStatus, 3000));
            }}
            setTimeout(checkStatus, 3000);
        </script>
    </head>
    <body>
        <div class="card">
            <div class="spinner"></div>
            <h1>Planning Your Trip To</h1>
            <div class="destination">{destination} 🌍</div>
            <div class="step"><span>🔍</span><span>Researcher: Gathering info...</span></div>
            <div class="step"><span>🗓️</span><span>Planner: Building itinerary...</span></div>
            <div class="step"><span>🎨</span><span>HTML Writer: Designing page...</span></div>
            <div class="progress-bar"><div class="progress-fill"></div></div>
            <p class="note">⏳ This takes 2-4 minutes. Please wait...</p>
        </div>
    </body>
    </html>
    """


# ═══════════════════════════════════════
#   STATUS — Check Progress
# ═══════════════════════════════════════
@app.route("/status")
def status():
    from flask import jsonify
    return jsonify({
        "status": state["status"],
        "step": state["step"]
    })


# ═══════════════════════════════════════
#   RESULT — Show Final HTML
# ═══════════════════════════════════════
@app.route("/result")
def result():
    if state["status"] != "done":
        return redirect(url_for("home"))
    return state["result"]


# ═══════════════════════════════════════
#   ERROR PAGE
# ═══════════════════════════════════════
@app.route("/error_page")
def error_page():
    return f"""
    <html><body style="font-family:sans-serif;text-align:center;padding:50px;">
        <h1>❌ Something went wrong</h1>
        <p style="color:red;margin:20px 0">{state['error']}</p>
        <a href="/" style="background:#667eea;color:white;
        padding:12px 24px;border-radius:8px;text-decoration:none;">
        🔄 Try Again</a>
    </body></html>
    """


# ═══════════════════════════════════════
#   RUN SERVER
# ═══════════════════════════════════════
if __name__ == "__main__":
    print("\n" + "="*50)
    print("🌍  AI Travel Planner — Web App")
    print("="*50)
    print("🌐  Open: http://localhost:5000")
    print("="*50 + "\n")
    app.run(debug=False, port=5000)