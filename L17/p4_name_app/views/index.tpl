<html>
	<head>
		<title>
			Greeting App by Easha 
		</title>
		<style>
			*{
			font-size:50px;
			text-align:center;
			}
			body {
			background-color: linen;
			}
		</style>
	</head>
	<body>
		<h1>Greeting App </h1>
		<form method ="POST">
			<input type="text"
				name="name" placeholder="Enter Name"/>
			<br/><br/>
			<input type="submit">
		</form>
		<h2>{{msg}}</h2>
	</body>
</html>