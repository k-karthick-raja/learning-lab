# Stream — Many Results Over Time

- Future = one result later, Stream = many results, one by one
- Token counter example: one token is Future, counter calling numbers is Stream
- Values come over time, not all together

```dart
Stream<int> counter() async* {
  for (var i = 1; i <= 3; i++) {
    await Future.delayed(Duration(seconds: 1));
    yield i;
  }
}

void main() {
  counter().listen((n) => print(n));
  print('started');
}
// started, then 1, 2, 3 — one second gap each
```

# async* and yield

- `async*` = stream function, gives many values
- `yield` = give one value, function continues
- `async` + `return` = one result, function stops
- `async*` + `yield` = many results, function continues

# listen — Hear Every Value

- `listen` runs for every value the stream gives
- `listen` does not wait, next line runs first
- Error in stream: `onError` catches it

```dart
counter().listen(
  (n) => print(n),
  onError: (e) => print('error: $e'),
);
```

# Cancel — Memory Leak Trap

- Listen panna, cancel pannanum
- Cancel pannala na subscription lives, memory leak
- Screen close aana, subscription cancel must

```dart
var sub = counter().listen((n) => print(n));
// later, when screen closes:
sub.cancel();
```

# await for — Listen in Order

- `await for` = listen, but code reads in order
- `listen`: next line runs immediately
- `await for`: waits for stream to finish, then next line

```dart
await for (var n in counter()) {
  print(n);
}
print('done'); // after 1, 2, 3
```

# Flutter Connect — StreamBuilder and BLoC

- BLoC state is a Stream, new state vandha UI rebuild
- `StreamBuilder` three states: waiting, data, error
- Waiting: loading shows, data: UI shows, error: error UI shows

***Future = one later, Stream = many over time, listen = cancel marakkadha.***
