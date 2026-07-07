<html>
	<head>
		<title>
			Even Odd App by Easha
		</title>
		<style>
			*{
			font-size:40px;
			text-align:center;
			}
			body{
			background-color:lightblue;
			}
		</style>
	</head>
	<body>
		<h1>Even Odd App</h1>
		<form method="POST">
			<input type="text" 
				name="num" 
				placeholder="Enter Integer"/>
			<br/><br/>
			<input type="submit" value="Find Even/Odd"/>
		</form>
		<h2>{{msg}}</h2>	
	</body>
</html>