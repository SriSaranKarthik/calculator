# Ex.No: 06 – JavaScript Calculator

## Date: 25/11/2026

## AIM

To design and develop a simple calculator using HTML, CSS, and JavaScript to perform basic arithmetic operations such as addition, subtraction, multiplication, and division.

## ALGORITHM

1. Create an HTML page to design the calculator interface.
2. Create a display field to show the numbers and calculation results.
3. Create buttons for digits from 0 to 9 and arithmetic operators.
4. Use CSS to arrange and style the calculator buttons and display.
5. Write JavaScript functions to handle button clicks.
6. Store the entered numbers and operators in the calculator display.
7. Use JavaScript to evaluate the arithmetic expression.
8. Display the calculated result on the calculator screen.
9. Provide a clear button to reset the calculator.
10. Test the calculator with different arithmetic operations.

## PROGRAM

```html
<!DOCTYPE html>
<html>
<head>
    <title>Simple Calculator</title>

    <style>
        body {
            font-family: Arial;
            background-color: lightblue;
            text-align: center;
        }

        .calculator {
            background: white;
            width: 300px;
            margin: 80px auto;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 0 10px gray;
        }

        input {
            width: 90%;
            height: 40px;
            font-size: 22px;
            margin-bottom: 15px;
            text-align: right;
        }

        button {
            width: 55px;
            height: 50px;
            margin: 5px;
            font-size: 20px;
            cursor: pointer;
            background-color: navy;
            color: white;
            border: none;
            border-radius: 5px;
        }

        button:hover {
            background-color: blue;
        }
    </style>
</head>

<body>

    <div class="calculator">

        <h2>Simple Calculator</h2>

        <input type="text" id="display" readonly>

        <br>

        <button onclick="clearDisplay()">C</button>
        <button onclick="addValue('/')">/</button>
        <button onclick="addValue('*')">*</button>
        <button onclick="deleteLast()">DEL</button>

        <br>

        <button onclick="addValue('7')">7</button>
        <button onclick="addValue('8')">8</button>
        <button onclick="addValue('9')">9</button>
        <button onclick="addValue('-')">-</button>

        <br>

        <button onclick="addValue('4')">4</button>
        <button onclick="addValue('5')">5</button>
        <button onclick="addValue('6')">6</button>
        <button onclick="addValue('+')">+</button>

        <br>

        <button onclick="addValue('1')">1</button>
        <button onclick="addValue('2')">2</button>
        <button onclick="addValue('3')">3</button>
        <button onclick="calculate()">=</button>

        <br>

        <button onclick="addValue('0')">0</button>
        <button onclick="addValue('.')">.</button>

    </div>

    <script>

        function addValue(value) {
            document.getElementById("display").value += value;
        }

        function clearDisplay() {
            document.getElementById("display").value = "";
        }

        function deleteLast() {
            let display = document.getElementById("display");
            display.value = display.value.slice(0, -1);
        }

        function calculate() {
            let display = document.getElementById("display");

            try {
                let expression = display.value;

                if (!/^[0-9+\-*/.() ]+$/.test(expression)) {
                    throw new Error("Invalid expression");
                }

                let result = Function('"use strict"; return (' + expression + ')')();

                if (!Number.isFinite(result)) {
                    throw new Error("Invalid calculation");
                }

                display.value = result;

            } catch (error) {
                display.value = "Error";
            }
        }

    </script>

</body>
</html>
```

## OUTPUT
![alt text](<Screenshot 2026-12-08 103941.png>)
![alt text](<Screenshot 2026-12-08 103956.png>)
![alt text](<Screenshot 2026-12-08 104000.png>)
## RESULT

Thus, a JavaScript-based calculator was successfully designed and developed to perform basic arithmetic operations using HTML, CSS, and JavaScript.