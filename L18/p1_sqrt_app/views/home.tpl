<html>
	<head>
		<title>
			SquareRoot App by Easha
		</title>
		<style>
			*{
				font-size:60px;
				text-align:center;
				font-family:Courier;
			}
			body{
				background-color:azure;
			}
		</style>
	</head>
	<body>
		<h1>SquareRoot App</h1>
		<form method="POST">
			<input type="number"
				step="any"
				name="num"
				placeholder="Enter Number"
				min=0.0
				required/>
			<br/><br/>
			<input type="submit"
				value="Find Square Root"/>
		</form>
		<h2>
			{{msg}}
		</h2>
	</body>
</html>