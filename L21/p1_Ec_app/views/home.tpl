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
			table{
				margin:auto;
				width:80%;
			}
			th,td{
				padding:0.5%;
			}
		</style>	
	</head>
	<body>
		<div class="nav">
			<a href="/">Home</a>
			<a href="/create">Create</a>
		</div>
		<h1>
			Easha's Cafe
		</h1>
		<table border="5">		
			<thead>
				<tr>
					<th>Food</th>
					<th>Reviews</th>
				</tr>
			</thead>
			<tbody>
				% for m in msg:
				<tr>
					<td>{{m[0]}}</td>
					<td>{{m[1]}}</td>
				</tr>
				% end
			</tbody>
		</table>
	</body>
</html>