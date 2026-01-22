function add_subject(){
    let subject_body=document.getElementById("subjects-body");
    let sub_row=subject_body.rows.length+1;
    let new_row=document.createElement("tr");
    new_row.innerHTML=`
    <td>Subject ${sub_row}</td>
    <td><input type="number" name="marks[]" placeholder="e.g. 85" ></td>
    <td><input type="number" name="credits[]" placeholder="3" ></td>
    <td><button class="delete-btn" onclick="deleteRow(this)">Delete</button></td>`
    
    subject_body.appendChild(new_row);
};
function deleteRow(btn){
    btn.closest("tr").remove()
};