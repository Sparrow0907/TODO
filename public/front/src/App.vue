<script>
</script>

<template>
    <div class="page">
        <div class="header">

            <H1>Мои задачи</H1>

            <div class="header-botton">

                <button>Задачи</button>

                <button>Категории</button>

            </div>
        </div>

        <div class="enter">

            <div class="enter-top">
                <input type="text" placeholder="Введите задачу">
                <button>Добавить</button> 
            </div>

            <button>Очистить поле</button>
        </div>
    </div>

    <div class="dinamic-list">
        <ul>
             <li>1</li>

        </ul>
       
    </div>
</template>


<style scoped>
.header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-radius: 20px;
    border: solid rgb(146, 74, 22);
    background-color: rgb(126, 53, 20);
    width: 100%;           /* растянуть на всю ширину */
}

.header h1 {
    margin-left: 20px;
}

.header-botton {
    display: flex;
    gap: 20px;
    margin-right: 20px;
    }

.header-botton button{
    background: none;
    border: none;
    color: aliceblue;
    font-size: 14px;
    transition: transform 0.3s;
}

.header-botton button:hover{
    transform: scale(1.1);
    cursor: pointer;
}
.enter {
    margin-top: 10px;
    border-radius: 20px;
    border: solid rgb(146, 74, 22);
    background-color: rgb(126, 53, 20);
    width: 100%;           /* растянуть на всю ширину */
}
    
.enter-top {
    display: flex;
    align-items: center;
}

.enter-top input {
    width: 60%;
    height: 30px;
    background-color: rgb(82, 25, 5);
    border-radius: 20px;
    margin: 20px;
}

.enter-top input[type="text"] {
    font-size: 16px;        /* Размер шрифта */
    color: #cfbcbc;              /* Цвет текста */
    font-family: Arial, sans-serif;  /* Шрифт */
    padding: 8px;            /* Отступы внутри поля */
}



.enter button {
    margin: 10px;
    margin-left: 20px;
    background: rgb(141, 84, 46);
    border: solid 2px;
    border-radius: 20px;
    color: aliceblue;
    font-size: 14px;
    transition: transform 0.3s;
    padding: 10px;
}

.enter button:hover {
    transform: scale(1.1);
    cursor: pointer;
}

.enter-top button {
    background: none;
    border: solid 2px;
    border-radius: 4px;
    color: aliceblue;
    font-size: 14px;
    transition: transform 0.3s;
}

.enter-top button:hover {
    transform: scale(1.1);
    cursor: pointer;
}


.dinamic-list {
    margin-top: 10px;
    padding: 10px;
    border-radius: 20px;
    border: solid rgb(146, 74, 22);
    background-color: rgb(126, 53, 20);
    width: 100%;           /* растянуть на всю ширину */
}

</style>

<style>
body {
    background-color: rgb(46, 23, 14);
    color: rgb(216, 182, 182)
}
</style>