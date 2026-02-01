You can use the below templates to provide your response in the Langsmith Studio.

## Approve
```json
{"decisions": [{"type": "approve"}]}
```

## Edit
```json
{
  "decisions": [
    {
      "type": "edit",
      "edited_action": {
        "name": "send_email",
        "args": {
          "to": "john@example.com",
          "subject": "Updated subject",
          "body": "Updated message"
        }
      }
    }
  ]
}
```

## Reject
```json
{
  "decisions": [
    {
      "type": "reject",
      "message": "Reason for rejection"
    }
  ]
}
```