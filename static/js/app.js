async function analyzeEmail(){

    const subject =
        document.getElementById("subject").value;

    const email =
        document.getElementById("email").value;

    const response = await fetch("/analyze",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({

            subject:subject,

            email:email

        })

    });

    const result = await response.json();

    alert(

`Verdict: ${result.verdict}

Risk Score: ${result.risk_score}

ML Confidence: ${result.ml_confidence}%`

    );

}