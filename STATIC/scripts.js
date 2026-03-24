const form = document.getElementById("form");
const btn = document.getElementById("btn");
const result = document.getElementById("result");
const emoji = document.getElementById("emoji");
const card = document.querySelector(".card");


form.addEventListener("submit", function () {

    btn.innerText = "Scanning...";
    btn.disabled = true;

});


window.onload = function () {

    let text = result.innerText;


    if (text.includes("SPAM")) {

        result.style.color = "red";

        emoji.innerText = "😡";

        card.classList.add("shake");

        playSound("https://actions.google.com/sounds/v1/cartoon/clang_and_wobble.ogg");

    }


    if (text.includes("NOT")) {

        result.style.color = "lightgreen";

        emoji.innerText = "😄";

        confetti();

        playSound("https://actions.google.com/sounds/v1/cartoon/wood_plank_flicks.ogg");

    }

};



function playSound(src) {

    let audio = new Audio(src);
    audio.play();

}



function confetti() {

    for (let i = 0; i < 50; i++) {

        let div = document.createElement("div");

        div.style.position = "fixed";
        div.style.width = "6px";
        div.style.height = "6px";
        div.style.background = "yellow";

        div.style.left = Math.random()*100 + "vw";
        div.style.top = "-10px";

        div.style.animation = "fall 2s linear";

        document.body.appendChild(div);

        setTimeout(() => div.remove(),2000);

    }

}