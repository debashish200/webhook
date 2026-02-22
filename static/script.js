async function loadData(){
  const res = await fetch("/events");
  const data = await res.json();

  let ul = document.getElementById("list");
  ul.innerHTML = "";

  data.forEach(e=>{
    let text="";
    if(e.action=="push"){
      text = `${e.author} pushed to ${e.to_branch} on ${e.timestamp}`;
    }
    if(e.action=="pull_request"){
      text = `${e.author} submitted a pull request from ${e.from_branch} to ${e.to_branch} on ${e.timestamp}`;
    }
    if(e.action=="merge"){
      text = `${e.author} merged branch ${e.from_branch} to ${e.to_branch} on ${e.timestamp}`;
    }

    let li = document.createElement("li");
    li.innerText = text;
    ul.appendChild(li);
  });
}

loadData();
setInterval(loadData,15000);