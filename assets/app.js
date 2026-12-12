(function(){
  var btn=document.querySelector('.menu-btn');
  var nav=document.querySelector('nav.main');
  if(btn&&nav){btn.addEventListener('click',function(){nav.classList.toggle('open');btn.setAttribute('aria-expanded',nav.classList.contains('open'));});}
  var y=document.getElementById('year'); if(y){y.textContent=new Date().getFullYear();}

  // Preselect service/condition from URL params (?service=...&condition=...)
  var params=new URLSearchParams(window.location.search);
  ['service','condition'].forEach(function(k){
    var v=params.get(k); if(!v) return;
    var el=document.getElementById(k);
    if(el){ for(var i=0;i<el.options.length;i++){ if(el.options[i].value===v||el.options[i].text===v){el.selectedIndex=i;break;} } }
  });

  var form=document.getElementById('booking-form');
  if(form){
    form.addEventListener('submit',function(e){
      e.preventDefault();
      function val(id){var el=document.getElementById(id);return el?el.value.trim():'';}
      var setting=(form.querySelector('input[name="setting"]:checked')||{}).value||'';
      var lines=[
        'Assalam-o-Alaikum, I would like to book a consultation with Care & Cure Physiotherapy & Rehabilitation Institute.',
        '',
        'Service: '+val('service'),
        'Condition / problem: '+val('condition'),
        'Patient name: '+val('patient-name'),
        'Patient age: '+val('patient-age'),
        'Phone / WhatsApp: '+val('phone'),
        'Area in Karachi: '+val('area'),
        'Preferred setting: '+setting,
        'Staff gender preference: '+val('gender'),
        'Preferred date: '+val('date'),
        'Preferred time: '+val('time'),
        'Notes: '+val('notes')
      ];
      var url='https://wa.me/923369900452?text='+encodeURIComponent(lines.join('\n'));
      window.open(url,'_blank','noopener');
    });
  }
})();

(function(){
  document.documentElement.classList.add('js');
  var els=document.querySelectorAll('.reveal');
  if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')});return;}
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){ if(en.isIntersecting){en.target.classList.add('in'); io.unobserve(en.target);} });
  },{threshold:0.08, rootMargin:'0px 0px -40px 0px'});
  els.forEach(function(e){io.observe(e)});
})();
