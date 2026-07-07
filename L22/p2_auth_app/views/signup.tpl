<html>
	<head>
		<title>Authentication App</title>
		<style>
		*{
			font-family:Calibria;
			font-size:30px;
			text-align:center;
			margin:2%;
			
		}
		body{
			background-color:#FFEFF3;
		
		}
		.nav a{
			font-size:25px;
			margin:5%;
		}
			 
		</style>	
	</head>
	<body>
		
		<div class="nav">
			<a href ="/signup">Signup</a>
			<a href ="/login">Login</a>
		</div>
		<h1>Signup Page</h1>
		<form method="POST">
			<input type = "Text" 
				name = "un"
				placeholder="Enter Username"
				required/>
			<br/>
			<input type = "password" 
				name = "pw"
				placeholder="Enter Password"
				required/>
			<br/>
			<input type = "password" 
				name = "cpw"
				placeholder="Enter Confirm Password"
				required/>
			<br/><br/>
			<input type = "submit" 
				value = "Register"/>
		</form>
		<h2>
			{{msg}}
		</h2>
		
	</body>
</html>