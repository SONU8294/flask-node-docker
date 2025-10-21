const express = require('express');
const bodyParser = require('body-parser');
const axios = require('axios');

const app = express();
app.use(bodyParser.urlencoded({ extended: true }));
app.use(express.static('public'));

app.get('/', (req, res) => {
    res.sendFile(__dirname + '/public/index.html');
});

app.post('/submit', async (req, res) => {
    const { itemID, itemName, itemDescription } = req.body;
    try {
        await axios.post('http://backend:5000/submittodoitem', { 
            itemID, itemName, itemDescription
        });
        res.send('Form submitted successfully!');
    } catch (err) {
        console.error(err);
        res.send('Error submitting form');
    }
});

app.listen(3000, () => console.log('Frontend running on port 3000'));
