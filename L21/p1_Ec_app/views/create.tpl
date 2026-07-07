<html>
	<head>
		<title>
			Easha's Cafe
		</title>
		<style>
			*{
				font-size:30px;
				text-align:center;
				font-family:Cambria;
			}
			body{
				background-color:azure;
			}
			.nav a{
				margin:10%;
			}
			textarea{
				resize:none;
			}
		</style>	
	</head>
	<body>
		<div class="nav">
			<a href="/">Home</a>
			<a href="/create">Create</a>
		</div>
		<h1>
			Post Your Review
		</h1>
		<form method="POST">
			<textarea
				name="food"
				placeholder="Enter Food Details"
				rows=3
				cols=40
				required></textarea>
			<br/><br/>
			<textarea
				name="review"
				placeholder="Enter Your Review"
				rows=5
				cols=40
				required></textarea>
			<br/><br/>
			<input type="submit"
				value="Post Review"/>
		</form>
		<h2>
			{{msg}}
		</h2>
	</body>
</html>