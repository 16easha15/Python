<html>
<head>
    <title>Motivation App</title>

    <style>
        *{
            margin:0;
            padding:0;
            box-sizing:border-box;
            font-family:Arial, sans-serif;
        }

        body{
            background: linear-gradient(135deg, #ff9a9e, #fad0c4, #fad0c4);
            min-height:100vh;
            display:flex;
            justify-content:center;
            align-items:center;
        }

        .container{
            background:rgba(255,255,255,0.95);
            width:600px;
            padding:40px;
            border-radius:20px;
            box-shadow:0 10px 25px rgba(0,0,0,0.2);
            text-align:center;
        }

        h1{
            color:#6a0572;
            margin-bottom:25px;
            font-size:40px;
        }

        input[type="submit"]{
            background:#6a0572;
            color:white;
            border:none;
            padding:15px 35px;
            font-size:20px;
            border-radius:30px;
            cursor:pointer;
            transition:0.3s;
        }

        input[type="submit"]:hover{
            background:#a4508b;
            transform:scale(1.05);
        }

        .quote-box{
            margin-top:30px;
            padding:20px;
            background:#fff5fc;
            border-left:6px solid #6a0572;
            border-radius:10px;
        }

        .author{
            color:#6a0572;
            font-size:24px;
            font-weight:bold;
            margin-top:15px;
        }

        .quote{
            color:#333;
            font-size:22px;
            line-height:1.6;
        }
    </style>
</head>

<body>

    <div class="container">
        <h1>🌟 Motivation App 🌟</h1>

        <form method="POST">
            <input type="submit" value="Show Message">
        </form>

        <div class="quote-box">
            <div class="quote">{{quote}}</div>
            <div class="author">— {{author}}</div>
        </div>
    </div>

</body>
</html>