<html>
	<head>
		<title>
			Live Crypto Price App
		</title>
		<style>
			*{
				font-size:30px;
				text-align:center;
				font-family:Cambria;
			}
			body{
				background-color:linen;
				margin-top:20px;
			}
			table{
				width:80%;
				margin:auto;
			}
			img{
				height:50px;
				width:auto;
			}
		</style>
	</head>
	<body>

		<h1>
			Live Crypto Price App
		</h1>

		<form method="POST">
			<input type="submit"
				value="Show Price"
				name="show"
			/>
		</form>

		<form method="POST">
			<input type="text"
				name="name"
				placeholder="Enter Name to filter"
			/>
			<input type="submit"
				value="Filter"
				name="filter"
			/>
		</form>
		<table border="5">
			<thead>
				<tr>
					<th>Name</th>
					<th>Current Price</th>
					<th>Icon</th>
					<th>Rank</th>
				</tr>
			</thead>

			<tbody>
				% for m in msg:
				<tr>
					<td>{{m["name"]}}</td>
					<td>₹{{m["current_price"]}}</td>
					<td>
						<img src="{{m['image']}}">
					</td>
					<td>{{m["market_cap_rank"]}}</td>
				</tr>
				% end
			</tbody>
		</table>

	</body>
</html>