
from logging import Logger
from logging import getLogger

from human_id import generate_id

from pytest import fixture
from pytest import raises

from tests.TestBase import TestBase

from pygmlparser.Edge import Edge
from pygmlparser.exceptions.GMLParseException import GMLParseException


@fixture(name='moduleLogger')
def setUpModule():
    TestBase.setUpLogging()
    moduleLogger: Logger = getLogger(__name__)

    return moduleLogger


@fixture(name='edge')
def setUp():

    edge: Edge = Edge(id=generate_id())

    return edge


def testPerfection(edge):

    try:
        edge.source = generate_id()
        edge.target = generate_id()
        edge.validate(22)
    except GMLParseException as e:
        assert False, f'Should not get an exception: {e}'


def testNoSource(edge):
    with raises(expected_exception=GMLParseException):
        edge.validate(22)


def testNoTarget(edge):
    edge.source = generate_id()
    with raises(expected_exception=GMLParseException):
        edge.validate(22)


def testEmptySource(edge):
    edge.source = ''
    edge.target = generate_id()
    with raises(expected_exception=GMLParseException):
        edge.validate(22)


def testEmptyTarget(edge):
    edge.source = generate_id()
    edge.target = ''
    with raises(expected_exception=GMLParseException):
        edge.validate(22)
