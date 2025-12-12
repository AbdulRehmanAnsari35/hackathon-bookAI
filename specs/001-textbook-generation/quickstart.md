# Quickstart

This document provides a quickstart guide for the Textbook Generation feature.

## Generating a Textbook

To generate a textbook, make a POST request to the `/textbooks` endpoint with a JSON payload containing the topic of the textbook.

```json
{
  "topic": "The History of Artificial Intelligence"
}
```

The API will respond with the generated textbook in JSON format.

## Updating a Textbook

To update a textbook, make a PUT request to the `/textbooks/{textbookId}` endpoint with a JSON payload containing the updated textbook data.
