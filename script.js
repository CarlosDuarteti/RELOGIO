const horas = document.getElementById('horas');
const minutos = document.getElementById('minutos');
const segundos = document.getElementById('segundos');

setInterval(
    function time(){
        let agora = new Date();
        let hr = agora.getHours();
        let min = agora.getMinutes();
        let sec = agora.getSeconds();

        if (hr < 10) hr = '0' + hr;
        if (min< 10) min = '0' + min;
        if (sec < 10) sec = '0' + sec;

        horas.textContent = hr;
        minutos.textContent = min;
        segundos.textContent = sec;
    }
)