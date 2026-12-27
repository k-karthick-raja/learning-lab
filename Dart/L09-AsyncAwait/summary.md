| Concept | One-Line Memory |
|---|---|
| Future | Token, result coming later |
| await | Wait here, then continue in order |
| async | Needed for await, always returns Future |
| Queue | Current code first, even zero delay waits |
| try/catch | Error comes, fallback runs |
| then/catchError | Success / error without await |
| Future.wait | Many calls together, faster |
| FutureBuilder | Waiting, data, error — three states |

# Most Important Lessons

- Dart does not wait by default, Future goes to queue
- 1, 3, 2 order is the interview trap
- API fail must have fallback, app must not break
