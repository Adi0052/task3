from flask import Flask, Response

app = Flask(__name__)

CSS = """
  body{margin:0;padding:0;font-family:Arial,Helvetica,sans-serif;background:#0f0f17;color:#f2f2f7;display:flex;flex-direction:column;align-items:center;justify-content:center;height:100vh}
  h1{margin-bottom:20px}
  .board{display:grid;grid-template-columns:repeat(3,100px);grid-template-rows:repeat(3,100px);gap:5px}
  .cell{display:flex;align-items:center;justify-content:center;font-size:42px;font-weight:bold;background:#1e1e28;border-radius:8px;cursor:pointer;transition:background .2s}
  .cell:hover{background:#2c2c3a}
  .cell.taken{cursor:not-allowed}
  #status{margin:20px;font-size:20px}
  button{padding:10px 18px;font-size:16px;border:none;border-radius:8px;background:#ff3b3b;color:#fff;cursor:pointer}
  button:hover{opacity:0.85}
"""

JS = """
<script>
  let board=["","","","","","","","",""];
  let current="X"; 
  let gameActive=true;

  const wins=[[0,1,2],[3,4,5],[6,7,8],
              [0,3,6],[1,4,7],[2,5,8],
              [0,4,8],[2,4,6]];

  function render(){
    board.forEach((val,i)=>{
      const cell=document.getElementById("c"+i);
      cell.textContent=val;
      if(val) cell.classList.add("taken");
      else cell.classList.remove("taken");
    });
  }

  function checkWin(){
    for(const combo of wins){
      const [a,b,c]=combo;
      if(board[a] && board[a]===board[b] && board[a]===board[c]){
        document.getElementById("status").textContent=current+" Wins!";
        gameActive=false;
        return true;
      }
    }
    if(!board.includes("")){
      document.getElementById("status").textContent="It's a Draw!";
      gameActive=false;
      return true;
    }
    return false;
  }

  function play(i){
    if(!gameActive || board[i]) return;
    board[i]=current;
    render();
    if(!checkWin()){
      current=current==="X"?"O":"X";
      document.getElementById("status").textContent="Turn: "+current;
    }
  }

  function reset(){
    board=["","","","","","","","",""];
    current="X";gameActive=true;
    document.getElementById("status").textContent="Turn: X";
    render();
  }

  window.onload=()=>{
    render();
    document.getElementById("status").textContent="Turn: X";
  }
</script>
"""

HTML = f"""
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Tic-Tac-Toe</title>
  <style>{CSS}</style>
</head>
<body>
  <h1>🎮 Tic-Tac-Toe</h1>
  <div class="board">
    <div class="cell" id="c0" onclick="play(0)"></div>
    <div class="cell" id="c1" onclick="play(1)"></div>
    <div class="cell" id="c2" onclick="play(2)"></div>
    <div class="cell" id="c3" onclick="play(3)"></div>
    <div class="cell" id="c4" onclick="play(4)"></div>
    <div class="cell" id="c5" onclick="play(5)"></div>
    <div class="cell" id="c6" onclick="play(6)"></div>
    <div class="cell" id="c7" onclick="play(7)"></div>
    <div class="cell" id="c8" onclick="play(8)"></div>
  </div>
  <div id="status"></div>
  <button onclick="reset()">Reset</button>
  {JS}
</body>
</html>
"""

@app.route("/")
def game() -> Response:
    return Response(HTML, mimetype="text/html")

if __name__ == "__main__":
    app.run(debug=True)
