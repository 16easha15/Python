<html>
	<head>
		<title>
			Easha's Institute of Technology
		</title>
		
		<style>
			*{
				margin:0;
				padding:0;
				box-sizing:border-box;
				font-family:Cambria;
			}
			body{
				background:linear-gradient(135deg,#0F4C81,#4A90E2,#EAF6FF);
				min-height:100vh;
				padding:30px;
			}
			h1{
				text-align:center;
				color:white;
				font-size:52px;
				margin-bottom:25px;
				text-shadow:3px 3px 8px rgba(0,0,0,0.35);
				letter-spacing:2px;
			}
			.nav{
				text-align:center;
				margin-bottom:35px;
			}
			.nav a{
				text-decoration:none;
				background:#003366;
				color:white;
				padding:12px 30px;
				margin:0px 15px;
				border-radius:30px;
				font-size:22px;
				font-weight:bold;
				box-shadow:0px 6px 15px rgba(0,0,0,0.3);
				transition:0.4s;
			}
			.nav a:hover{
				background:#0056B3;
				transform:translateY(-4px);
			}
			table{
				width:90%;
				margin:auto;
				border-collapse:collapse;
				background:rgba(255,255,255,0.96);
				border-radius:18px;
				overflow:hidden;
				box-shadow:0px 12px 30px rgba(0,0,0,0.35);
			}
			th{
				background:#003366;
				color:white;
				padding:18px;
				font-size:28px;
			}	
			td{
				padding:16px;
				font-size:24px;
				text-align:center;
				border-bottom:1px solid #dddddd;
			}
			tr:nth-child(even){
				background:#F4F9FF;
			}
			tr:hover{
				background:#DDEEFF;
				transition:0.3s;
			}
			button{
				border:none;
				padding:10px 18px;
				border-radius:8px;
				cursor:pointer;
				font-size:18px;
				font-weight:bold;
				transition:0.3s;
				box-shadow:0px 4px 10px rgba(0,0,0,0.2);
			}	
			button a{
				text-decoration:none;
				color:white;
			}
			td:nth-child(4) button{
				background:#DC3545;
			}
			td:nth-child(4) button:hover{
				background:#B02A37;
				transform:scale(1.08);
			}
			td:nth-child(5) button{
				background:#0D6EFD;
			}
			td:nth-child(5) button:hover{
				background:#084298;
				transform:scale(1.08);
			}
			table{
				animation:fadeIn 0.8s ease-in-out;
			}
			@keyframes fadeIn{
			from{
				opacity:0;
				transform:translateY(30px);
			}
			to{
				opacity:1;
				transform:translateY(0px);
			}
		}
		</style>
	</head>
	<body>
		<h1>Easha's Institute of Technology</h1>	
		<div class="nav">
			<a href="/">Home</a>
			<a href="/create">Create</a>
		</div><br/>
		<table border="5">
			<thead>
				<tr>
					<th>Rno</th>
					<th>Name</th>
					<th>Marks</th>
					<  th>Delete</th>
					<th>Edit</th>
				</tr>
			</thead>
			<tbody>
				% for m in msg:
				<tr>
					<td>{{ m[0] }}</td>
					<td>{{ m[1] }}</td>
					<td>{{ m[2] }}</td>
					<td><button 
					onclick="return confirm('R u sure?')"><a href="/delete/{{m[0]}}">Delete</a></button></td>
					<td><button><a href="/edit/{{m[0]}}">Edit<a></button></td>
				</tr>
				% end
			</tbody>
		</table>
	</body>
</html>