from flask import Flask

app = Flask(__name__)

# ================= HOME PAGE =================
@app.route('/')
def home():
    return '''
<!DOCTYPE html>
<html>
<head>
<title>SwachhSetu</title>
<style>
body{font-family:Arial;background:#020617;color:white;text-align:center;}
a{padding:15px 25px;background:gold;color:black;text-decoration:none;border-radius:20px;}
</style>
</head>
<body>

<h1>SwachhSetu</h1>
<p>Clean City Digital Future</p>

<br><br>

<a href="/tracking">Track Complaint</a>
<a href="/adminlogin">Admin Login</a>
<a href="/complaint">Report Now</a>

</body>
</html>
'''

# ================= TRACKING PAGE =================
@app.route('/tracking')
def tracking():
    return '''
<h2>Tracking Page</h2>
<p>Map + Reports will be shown here</p>
<a href="/">Go Back</a>
'''

# ================= ADMIN LOGIN =================
@app.route('/adminlogin')
def adminlogin():
    return '''
<h2>Admin Login</h2>
<form>
<input placeholder="Username"><br><br>
<input type="password" placeholder="Password"><br><br>
<button>Login</button>
</form>
'''

# ================= COMPLAINT PAGE =================
@app.route('/complaint')
def complaint():
    return '''
<h2>Report Complaint</h2>
<form>
<input placeholder="Enter Location"><br><br>
<textarea placeholder="Describe issue"></textarea><br><br>
<button>Submit</button>
</form>
'''

# ================= RUN =================
if __name__ == '__main__':
    app.run(debug=True)