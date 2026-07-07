<html>
	<head>
		<title>
			Authentication App			
		</title>
		<Style>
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
		</Style>
	</head>
	<body>
		<div class ="nav">
			<a href="/signup">Signup</a>
			<a href="/login">Login</a>
		</div>
		<h1>Login Page</h1>
		<form method="POST">
			<input type="text"
				name="un"
				placeholder="Enter Username"
				required/>
				<br/>
			<input type="password"
				name="pw"
				placeholder="Enter password"
				required/>
				<br/>
			<input type="submit"
				value="Submit"/>
		</form>
		
	</body>
</html>