<html>
	<head>
		<title>	
			Live Multi-CC App
		</title>
		<style>
			*{
				font-size:45px;
				text-align:center;
				font-family:Cambria;
				margin:10px;
			}
			body{
				background-color:azure;
			}
		</style>
	</head>
	<body>
		<h1>Live Multi-Currency Converter App</h1>
		<form method = "POST">
			<input type ="number"
				step ="0.01"
				name="amt"
				placeholder="Enter Amount"
				min=0.1
				required/>
			<br/><br/>
			<label>Source</label>
			<select name="src">
			<option value="INR">INR</option>
			<option value="USD">USD</option>
			<option value="SGD">SGD</option>
			<option value="EUR">EUR</option>
			<option value="AUD">AUD</option>
			</select>
			<label>Destination</label>
			<select name="dest">
			<option value="INR">INR</option>
			<option value="USD">USD</option>
			<option value="SGD">SGD</option>
			<option value="EUR">EUR</option>
			<option value="AUD">AUD</option>
			</select>
			<input type="Submit" value="Convert">
		</form>
		<h2>{{msg}}</h2>
	</body>
</html>