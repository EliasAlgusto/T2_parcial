const form = document.getElementById("login");
const mensagem = document.getElementById("mensagem");

const API_URL = "http://127.0.0.1:8000/login";

form.addEventListener("submit", async function(event) {

    event.preventDefault();

    const usuario = {
        nome: document.getElementById("nome").value,
        gmail: document.getElementById("gmail").value,
        senha: document.getElementById("senha").value
    };

    try {

        const resposta = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(usuario)
        });

        const dados = await resposta.json();

        mensagem.textContent = dados.mensagem;
        mensagem.style.color = "green";

        form.reset();

    } catch (erro) {

        mensagem.textContent = "Erro ao salvar.";
        mensagem.style.color = "red";

        console.error(erro);
    }
});
