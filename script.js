
let btn = document.getElementById("btn");
let qText = document.getElementById("qtext");
let qAuth = document.getElementById("qauth");
btn.addEventListener("click", async ()=> {
    let r = await fetch("/quote");   
    let q = await r.json();        

    qText.innerText = `"${q.q}"`;    
    qAuth.innerText = "- " + q.a;   
});
