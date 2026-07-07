<html>
	<head>
		<title>
			Todo App
		</title>
		<style>
		*{
			font-family:Calibria;
			font-size:30px;
			text-align:center;
		}
		body{
			background-color:azure;
		}
		textarea{
			resize:none;
		}
		table{
			margin:auto;
			width:70%;
		}
		h1{
			background-color:black;
			color:white;
			border-radius:30px;
			padding:1%;
			width:60%;
			margin:auto;
		}
		th,td{
			padding:0.5%;
		}
		</style>
	</head>
	<body>
		<h1>Todo App</h1><br/>
		<form method="POST">
			<textarea 
			name="task"
			placeholder="Enter Task Details"
			rows=3
			cols=40
			required></textarea>
			<br/><br/>
			<input type="Submit"/>
		</form>
		<table border="3">
			<thead>
				<tr>	
					<th>Srno.</th>
					<th>Task Detail</th>
					<th>Delete</th>
				</tr>
			</thead>
			<tbody>
				%if msg:
					%for m in msg:
					<tr>	
						<td>{{m[0]}}</td>
						<td>{{m[1]}}</td>
						<td><button 
				onclick="return confirm('R u sure?')">
				<a href="/delete/{{m[0]}}">Delete</a></button>
						</td>
					</tr>
					%end
				%end
			</tbody>
		</table>
	</body>
</html>