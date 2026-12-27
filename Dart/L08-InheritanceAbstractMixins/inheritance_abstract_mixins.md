# Inheritance — extends

- Child class gets parent fields and methods free
- One parent only with `extends`
- Child `is` parent type also, `is` checks family
- `super` calls the parent

```dart
class Sweet {
  String name;
  Sweet(this.name);
  void taste() => print('$name is sweet');
}

class Halwa extends Sweet {
  Halwa() : super('halwa');
}
```

# Override

- Child writes the same method again, own version wins
- `@override` shows the intention, compiler checks the name
- `super.taste()` runs parent version first, then child adds more

# Abstract Class

- Idea only, no object can be created
- Nobody buys "Sweet", they buy Halwa or Laddu
- Empty method has no body, child must write it
- Ready methods in abstract class come free to child

```dart
abstract class Sweet {
  void pack() => print('packed'); // ready, free
  void taste(); // empty, child writes
}
```

# Interface — implements

- Promise list, nothing free
- Child must write every method, even ready ones
- Many interfaces allowed: `implements A, B`
- Missing one method is a compile error

```dart
class Laddu implements Sweet {
  @override
  void pack() => print('laddu packed');

  @override
  void taste() => print('laddu taste');
}
```

# Abstract vs Implements

| | Abstract + extends | Implements |
|---|---|---|
| Ready code free | ✅ | ❌ |
| Empty method child writes | ✅ | ✅ |
| Many parents | ❌ one only | ✅ many |
| Object from parent | ❌ abstract, no object | ✅ if normal class |

# Mixin — with

- Extra power added to a class, like extra topping
- Not a parent, not a promise
- Many mixins allowed in one class
- Flutter: `with TickerProviderStateMixin` gives animation power

```dart
mixin Discount {
  void offer() => print('10% offer');
}

class Halwa with Discount {}
```

# Flutter Connect

- Widget `extends StatelessWidget`, build method is override
- `State` class `extends State`, extra power comes with mixin
- Abstract repository: same promise, real class and test fake class

***extends = free parent, abstract = idea only, implements = full promise, with = extra power.***
