<html>
	<head>
		<title>
			Live CC App by Easha
		</title>
		<style>
			*{
				font-size:40px;
				text-align:center;
				font-family:Cambria,Arial;
			}
			body{
				background-color:honeydew;
			}
		</style>
	</head>
	<body>
		<h1>
			Live CC App by Easha
		</h1>
		<form method="POST">
			<input type="number"
				step="0.01"
				name="aid"
				placeholder="Enter Amt in $"
				required
			/>
			<br/><br/>
			<input type="submit" value="Convert to ₹"/>
		</form>
		<h2>
			{{msg}}
		</h2>
	</body>
</html>