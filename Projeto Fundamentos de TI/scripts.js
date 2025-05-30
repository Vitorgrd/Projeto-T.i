const button = document.querySelector('.button-tarefa') // html
const input = document.querySelector('.input-tarefa')
const listaCompleta = document.querySelector('.list-tarefa')


let lista = []


function addTarefa(){
    lista.push({
        tarefa: input.value,
        concluida: false
    })

    input.value = ''

mostrarTarefas()  

}

function mostrarTarefas(){

    let novaLi = ''   

    lista.forEach( (item, index) => {

        novaLi = novaLi + `

                <li class="tarefa ${item.concluida && "done"}">
                <img src="./img/cHECK.png" alt="Realizou tarefa" onclick="concluirTarefa(${index})"=>
                <p>${item.tarefa}</p>
                <img src="./img/lixo.png" alt="Tarefa lixeira" onclick="deletarItem(${index})">
             </li>




        `



    })

    listaCompleta.innerHTML = novaLi

    localStorage.setItem('listas',JSON.stringify(lista))

}

function concluirTarefa(index){
    lista[index].concluida = !lista[index].concluida

    mostrarTarefas()
}


function deletarItem(index){
    lista.splice(index, 1)


    mostrarTarefas()
}

function addTarefa() {
    if (input.value.trim() === '') {
        alert('Por favor, acrescente uma tarefa');
        return;
    }

    lista.push({
        tarefa: input.value,
        concluida: false
    });

    input.value = '';

    mostrarTarefas();
}

function recarregar(){

    const tarefasLocal = localStorage.getItem('listas')

    if (tarefasLocal){
        
            lista = JSON.parse(tarefasLocal)

    }

    mostrarTarefas()
}





recarregar()
button.addEventListener('click',addTarefa)