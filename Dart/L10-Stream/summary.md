| Concept | One-Line Memory |
|---|---|
| Future | One result later |
| Stream | Many results over time, one by one |
| async* | Stream function, gives many values |
| yield | Give one value, function continues |
| listen | Hear every value, next line runs first |
| onError | Stream error catch |
| cancel | Manual listen na cancel when done, illana memory leak. StreamBuilder cancels itself |
| await for | Listen in order, waits for finish |
| StreamBuilder | Waiting, data, error — three states |
| BLoC state | Stream. New, different state = UI rebuild |

# Most Important Lessons

- Future one, Stream many — interview first line
- yield continues, return stops
- Listen cancel marandha memory leak
- One line: Future = one later, Stream = many over time, listen = cancel marakkadha
