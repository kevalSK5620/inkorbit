(function(){var b=document.getElementById('mb'),m=document.getElementById('menu');if(!b||!m)return;
function s(){var o=m.classList.contains('o');b.firstChild.nodeValue=o?'Close ':'Menu ';b.setAttribute('aria-expanded',o)}
new MutationObserver(s).observe(m,{attributes:true,attributeFilter:['class']})})();