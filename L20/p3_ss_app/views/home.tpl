<html>
	<head>
		<title>
			Success Story App
		</title>
		<style>
			*{
				font-size:36px;
				text-align:center;
				font-family:Calibri;
			}
			body{
				background-color:lavender;
			}
		</style>
	</head>
	<body>
		<h1>
			Success Story App
		</h1>
		<form method="POST">
			<input type ="text"
				name="name"
				placeholder="Enter Name"
				pattern="[A-Za-z ]+"
				required/>
			<br/><br/>
			<input type ="text"
				name="company"
				placeholder="Enter Company Name"
				pattern="[A-Za-z ]+"
				required/>
			<br/><br/>
			<input type ="number"
				step="0.01"
				name="ctc"
				placeholder="Enter ctc"
				min="1.2"
				required/>
			<br/><br/>
			<input type="submit"/>
		</form>
		<h2>
			{{msg}}
		</h2>
	</body>
</html>
