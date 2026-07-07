<html>
	<head>
		<title>
			Temperature Converter App
		</title>
		<style>
			*{
				font-size:40px;
				text-align:center;
				font-family:Arial;
			}
			body{
				background-color:lightblue;
			}
			.fc{
				border:solid;
				width:60%;
				margin:auto;
				padding:2%;
				background-color:white;
				border-radius:30px;	
			}
			input[type=radio]
			{
				height:0.5em;
				width:2%;
			}
		</style>
		<script>
			function check(event)
			{
				let temp = document.getElementById("id_temp");
				let msg = document.getElementById("id_msg");
				if(temp.value ==="")
				{	
					alert("please enter temp");
					msg.textContent="";
					temp.focus();
					return false;
				}
				return true;
			}
		</script>
	</head>
	<body>
		<h1>Temperature Converter</h1>
		<div class="fc">
			<form method="POST" onsubmit="return check(event)">
			<input type="number"
				name="temp"
				placeholder="Enter Temperature"
				step="0.01"
				id="id_temp"/>
			<br/><br/>
			<input type = "radio" name="choice" value="c2f" checked=true/>Cel 2 Fah
			<input type = "radio" name="choice" value="f2c"/>Fah 2 Cel
			<br/><br/>
			<input type="submit" value="Convert"/>
			</form>
		</div>
		<h2 id="id_msg">
			{{msg}}
		</h2>
	</body>
</html>