# workspace-client

A small command line client for the Workspace API. It lists users and invoices.

```
python client.py users
python client.py invoices
```

The server address is read from `config.json`. Set your own key in `WORKSPACE_API_KEY`.
Do not use the credentials in `config.json`.
