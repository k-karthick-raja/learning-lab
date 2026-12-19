# Class and Object

- Class is the mould or design
- Object is one piece made from the mould
- Two objects are separate, changing one does not change the other
- `b = a` is the same object, two labels

```dart
class Sweet {
  String name;
  int price;
  Sweet(this.name, this.price);
}
```

# Constructor

- Runs when the object is created
- `this.name` sets the field directly
- Named constructor gives another way to create
- `:` initializer list sets fields before the object is ready

```dart
Sweet.free() : name = 'sample', price = 0;
```

# Final Fields

- Final field value cannot change after creation
- Const constructor needs all fields final

# Getter

- A method that looks like a field
- No brackets when calling
- Value is calculated fresh every time

```dart
int get total => price * qty;
```

# Static

- Belongs to the class, shared by all objects
- Normal field: every object has its own copy

# Private Field

- Underscore means private
- In Dart, private means same file

# copyWith

- New object with one change, old object safe
- BLoC state uses this pattern

# Equality

- `==` checks same object, not same values
- Two objects with same values are not equal by default
- `const` objects with same values are reused as one object
- Const means fixed at compile time, safe to reuse

***class = mould, object = piece, const = one piece reused, == = same piece check.***
