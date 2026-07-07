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
		<script>
			function check(event)
			{
				let num = document.getElementById("id_num");
				let msg = document.getElementById("id_msg");
			
				if(num.value ==="")
				{
					alert("please enter number");
					msg.textContent ="";
					num.focus();
					return false;
				}
				if(parseFloat(num.value)<0)
				{
					alert("please enter +ve number");
					msg.textContent="";
					num.focus();
					return false;
				}
				return true;
			}
		</script>
	</head>
	<body>
		<h1>SquareRoot App</h1>
		<form method="POST" onsubmit="return check(event)">
			<input type="number"
				step="any"
				name="num"
				placeholder="Enter Number"
				id = "id_num"
				/>
			<br/><br/>
			<input type="submit"
				value="Find Square Root"/>
		</form>
		<h2 id="id_msg">
			{{msg}}
		</h2>
	</body>
</html>