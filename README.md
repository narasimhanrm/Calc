# Ex.06 Design of a Standard Calculator

## Date: 16-12-2026

## AIM:
To design a web application for a standard calculator with minimum five operations using JavaScript.

## DESIGN STEPS:

### Step 1:
Clone the github repository and create Django admin interface.

### Step 2:
Change settings.py file to allow request from all hosts.

### Step 3:
Use CSS for creating attractive colors.

### Step 4:
Write JavaScript program for implementing five different operations.

### Step 5:
Validate the HTML and CSS code.

### Step 6:
Publish the website in Localhost.

## PROGRAM :
```
<html>
    <head>
        <title>calc</title>

        <style>
            body{
                font-family: Georgia, 'Times New Roman', Times, serif;
                background-color: brown;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
            }
            #Calc{
                
                background-color: bisque;
                width: 500px;
                height: 500px;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
            }

             input[type='button']{
                display: flex;
                flex-direction: row;
                align-items: center;
                justify-content: center;
                height: 80px;
                width: 80px;
                
            }

            input[type='text']{
                width: 400;
                
            }
            input[type='button']:hover{
                background-color:grey;
                
            }

            .col1,.col2,.col3,.col4,.col5{
                display: flex;
                flex-direction:column;
                
            }
             
            .col{
                display: flex;
                flex-direction: row;
                align-items: center;
                justify-content: center;

            }
            #clear{
                display: flex;
                flex-direction: row;
                height:160;

            }

            

        </style>
    </head>
    <body>
        <h1>NARASIMHAN RM</h1>
        <h1>26019371</h1>
        <div id ='Calc'> 
            <h1 align = 'center'> Simple calc</h1>
            <input type="text" id = 'Display'>
            
            <div class="col"> 
                <div class="col1">
                <input type="button" value="7" onclick="addToDisplay('7')">
                <input type="button" value="4" onclick="addToDisplay('4')">
                <input type="button" value="1" onclick="addToDisplay('1')">
                <input type="button" value="." onclick="addToDisplay('.')">
                
                </div>
                
                <div class="col2"> 
                    <input type="button" value="8" onclick="addToDisplay('8')">
                    <input type="button" value="5" onclick="addToDisplay('5')">
                    <input type="button" value="2" onclick="addToDisplay('2')">
                    <input type="button" value="0" onclick="addToDisplay('0')">
                </div>
                
                
                <div class="col3">
                    <input type="button" value="9" onclick="addToDisplay('9')">
                    <input type="button" value="6" onclick="addToDisplay('6')">
                    <input type="button" value="3" onclick="addToDisplay('3')">
                    <input type="button" value="=" onclick="calc()">
                    
                    
                    
                    
                </div>
                
                
                <div class="col4">
                    <input type="button" value="-" onclick="addToDisplay('-')">
                    <input type="button" value="X" onclick="addToDisplay('*')">
                    <input type="button" value="/" onclick="addToDisplay('/')">
                    <input type="button" value="+" onclick="addToDisplay('+')">

                </div>
                
                <div class="col5">
                    <input type="button" value="DEL" onclick="deleteLast()" id ='clear'>
                    <input type="button" value="AC" onclick="Clear()" id ='clear'>
                </div>
            


            </div>
            
        
        </div>
       
        


    <script>
        function addToDisplay(value){
            document.getElementById('Display').value += value
        }

        function Clear(value){
            document.getElementById('Display').value = ''
        }
        function deleteLast(value) {
             Display.value = Display.value.slice(0, -1) 
        }
        function calc() {
                if (Display.value === '') return;
                try {
                    Display.value = eval(Display.value);
                } 
                catch (error) {
                    Display.value = 'Error';
                }}
    </script>
    
    </body>

</html>

```

## OUTPUT:

![alt text](<Screenshot (47).png>)

## RESULT:
The program for designing a standard calculator using HTML, CSS and JavaScript is executed successfully.