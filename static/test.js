console.log("Test")

var prefix = window.location.protocol + "//" + window.location.hostname
console.log("prefix:", prefix)

fetch(prefix + '/effects').then(function(response) {
    return response.json();
  }).then(function(effects) {
    console.log(effects);
    var effectsDiv = document.getElementById("effects");
    effects.forEach(effectName => {
        var id = "effect_" + effectName;
        var effectInput = document.createElement("input");
        var effectLabel = document.createElement("label");
        var br = document.createElement("br")
        effectInput.id = id;
        effectInput.type = "radio";
        effectInput.name = "effects";
        effectInput.value = effectName;
        effectLabel.setAttribute("for", id);
        effectLabel.innerText = effectName;
        
        effectInput.addEventListener('change', function() {
            httpPost(prefix + "/current_effect", effectName);
        });
        
        effectsDiv.appendChild(effectInput);
        effectsDiv.appendChild(effectLabel);
        effectsDiv.appendChild(br);
    });

    fetch(prefix + '/current_effect').then(function(response) {
        return response.text();
      }).then(function(effect){
        console.log("effect: " + effect);
        document.getElementById("effect_"+effect).checked = true;
      }).catch(function(err) {
        console.log('Current Effect Fetch Error :-S', err);
      });

  }).catch(function(err) {
    console.log('Effects Fetch Error :-S', err);
  });


fetch(prefix + '/brightness').then(function(response) {
    return response.text();
}).then(function(brightness){
    console.log("brightness: " + brightness);
    var brightnessElement = document.getElementById("brightness");
    brightnessElement.value = brightness;
    brightnessElement.onchange = function(evt) {
        var v = brightnessElement.value;
        httpPost(prefix + "/brightness", v);
    }
}).catch(function(err) {
    console.log('Current Effect Fetch Error :-S', err);
});

function httpPost(url, value) {
    console.log("send() value:", value, " url: ", url);
    var xhr = new XMLHttpRequest();
    xhr.open("POST", url, true);
    xhr.setRequestHeader('Content-Type', 'application/json');
    //xhr.send(JSON.stringify({
    //    value: value
    //}));
    xhr.send(value);
}

