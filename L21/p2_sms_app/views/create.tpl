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

			.nav{
				text-align:center;
				margin-bottom:35px;
			}

			.nav a{
				text-decoration:none;
				color:white;
				background:#003366;
				padding:12px 28px;
				margin:0px 15px;
				border-radius:30px;
				font-size:22px;
				font-weight:bold;
				box-shadow:0px 6px 15px rgba(0,0,0,0.3);
				transition:0.3s;
			}

			.nav a:hover{
				background:#0056B3;
				transform:translateY(-4px);
			}

			h1{
				text-align:center;
				color:white;
				font-size:48px;
				margin-bottom:30px;
				text-shadow:3px 3px 8px rgba(0,0,0,0.35);
			}

			form{
				width:500px;
				margin:auto;
				padding:35px;
				background:rgba(255,255,255,0.25);
				backdrop-filter:blur(12px);
				border-radius:20px;
				border:2px solid rgba(255,255,255,0.35);
				box-shadow:0px 12px 30px rgba(0,0,0,0.35);
			}

			input[type="number"],
			input[type="text"]{
				width:100%;
				padding:15px;
				margin:12px 0px;
				font-size:22px;
				border:none;
				border-radius:10px;
				outline:none;
				background:white;
				box-shadow:0px 4px 10px rgba(0,0,0,0.15);
				transition:0.3s;
			}

			input[type="number"]:focus,
			input[type="text"]:focus{
				transform:scale(1.02);
				box-shadow:0px 0px 12px #007BFF;
			}

			input[type="submit"]{
				width:100%;
				padding:15px;
				margin-top:20px;
				font-size:24px;
				font-weight:bold;
				color:white;
				border:none;
				border-radius:10px;
				cursor:pointer;
				background:linear-gradient(to right,#007BFF,#00B4DB);
				box-shadow:0px 8px 18px rgba(0,0,0,0.3);
				transition:0.3s;
			}

			input[type="submit"]:hover{
				background:linear-gradient(to right,#0056B3,#0083B0);
				transform:scale(1.04);
			}

			::placeholder{
				color:#888;
				font-size:20px;
			}

			h2{
				margin-top:25px;
				text-align:center;
				color:white;
				font-size:28px;
				text-shadow:2px 2px 5px rgba(0,0,0,0.3);
			}
		</style>
	</head>
	<body>	
		<div class="nav">
			<a href="/">Home</a>
			<a href="/create">Create</a>
		</div>
		
		<h1>
			Fill the form
		</h1>
		<form method="POST">
		 	<input type="number" 
				name="rno"
				placeholder="Enter Rno"
				min=1
				required/>
			<br/><br/>
			<input type="text" 
				name="name"
				placeholder="Enter Name"
				required/>
			<br/><br/>
			<input type="number" 
				name="marks"
				placeholder="Enter Marks"
				min=0		
				max=100
				required/>
			<br/><br/>
			<input type="Submit" value="Save Student"/>	
		</form>
		<h2>
			{{msg}}
		</h2>
	</body>
</html>