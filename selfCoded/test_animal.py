from animal import Animal, Dog
import pytest


@pytest.fixture
def new_dog():
    return Dog()


def test_eat(new_dog):
    assert new_dog.eat() == "This dog eats so much"


def test_bark(new_dog):
    assert new_dog.bark() == "Dog is barking now"