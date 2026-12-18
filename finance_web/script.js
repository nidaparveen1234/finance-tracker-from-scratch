let total = 0
let transactionCount=0

const totl_exp=document.querySelector("#total-exp")
const totl_trans = document.querySelector("#total-trans")

const form = document.querySelector("#submit-form")
form.addEventListener("submit",function(event){
    event.preventDefault();
    const exp=expense.value;
    const cat=category.value;
    const dat=date.value
    expe = parseInt(exp)
    total += expe
    transactionCount+=1
    console.log(total)
    form.reset();
    
totl_exp.textContent = total
totl_trans.textContent = transactionCount
})


/*1. Variables (let, const)
2. DOM manipulation
3. document.querySelector()
4. Event listeners (addEventListener)
5. Form values (.value)
6. event.preventDefault()
7. Creating and inserting HTML elements*/