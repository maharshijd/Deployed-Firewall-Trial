const express = require('express');
const cors = require('cors');
const path = require('path');

const app = express();

app.use(cors());
app.use(express.json());

const users = [];
const posts = [];

app.post('/auth', (req, res) => {

    const { username, password, action } = req.body;

    if (action === 'register') {

        users.push({ username, password });

        return res.json({
            success: true
        });

    }

    if (action === 'login') {

        const user = users.find(
            u =>
                u.username === username &&
                u.password === password
        );

        if (user) {

            return res.json({
                success: true
            });

        }

        return res.status(401).json({
            success: false
        });

    }

});


app.get('/posts', (req, res) => {

    res.json(posts);

});


app.post('/posts', (req, res) => {

    posts.unshift({

        author: req.body.author,
        text: req.body.text

    });

    res.json({ success: true });

});


app.use(

    express.static(

        path.join(__dirname, '../frontend/build')

    )

);


app.get(/.*/, (req, res) => {

    res.sendFile(

        path.join(

            __dirname,
            '../frontend/build/index.html'

        )

    );

});


const PORT = 5001;

app.listen(PORT);
