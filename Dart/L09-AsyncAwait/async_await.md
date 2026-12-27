# Future — Result Later

- Future is a token: result is coming later, not now
- API call, file read, database read — all Future
- `Future<int>` means int result when ready
- `Future<void>` means nothing returns, only work finishes
- Dart does not wait by default, next line runs first

```dart
void main() {
  print('start');
  Future.delayed(Duration(seconds: 2), () => print('halwa ready'));
  print('end');
}
// start, end, halwa ready
```

# async / await — Wait Here

- `await` waits at that line, then continues in order
- Function with `await` inside must have `async`
- `async` function always returns a Future
- `await` waits only that function, app UI does not freeze

```dart
Future<String> getHalwa() async {
  await Future.delayed(Duration(seconds: 2));
  return 'halwa ready';
}

void main() async {
  print('start');
  var result = await getHalwa();
  print(result);
  print('end');
}
// start, halwa ready, end
```

# Queue Trap — Zero Delay Also Waits

- Even `Duration.zero`, Future goes to queue
- Current code finishes first, queue work runs after
- Interview trap, predict slowly

```dart
print('1');
Future.delayed(Duration.zero, () => print('2'));
print('3');
// 1, 3, 2
```

# Error Handling — try/catch

- `await` + `try/catch` is the clean way
- Error comes, catch block runs, result print does not run
- Fallback pattern: API fail, backup result shows

```dart
Future<String> fetchTip() async {
  throw Exception('no network');
}

void main() async {
  try {
    var tip = await fetchTip();
    print(tip);
  } catch (e) {
    print('fallback tip');
  }
}
```

# then / catchError — No Await Way

- `then` runs when Future completes successfully
- `catchError` runs when Future throws
- Same work as await, different style

```dart
getHalwa()
  .then((result) => print(result))
  .catchError((e) => print('error: $e'));
```

# Future.wait — Together Is Faster

- Two API calls one by one await = slow, times add
- `Future.wait` starts both together, waits for both
- Use when calls do not depend on each other

# Flutter Connect — FutureBuilder

- Three states: waiting, data, error
- Waiting: loading spinner shows
- Data: UI with result shows
- Error: error UI shows

***Future = result later, await = wait here, queue = current code first.***
