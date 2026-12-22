// WhiteNotes 013. Lee los extractos de una carpeta y deja una fila por día con movimiento.
// La ruta y los conceptos con fecha conocida se toman de la hoja Supuestos.
let
    Carpeta    = Excel.CurrentWorkbook(){[Name="RutaExtractos"]}[Content]{0}[Column1],
    Conocidos  = List.RemoveNulls(Excel.CurrentWorkbook(){[Name="PagosConocidos"]}[Content][Column1]),
    Archivos   = Table.SelectRows(Folder.Files(Carpeta), each Text.EndsWith(Text.Lower([Name]), ".csv")),
    Leer       = (b as binary) as table =>
                    Table.PromoteHeaders(Csv.Document(b, [Delimiter=",", Encoding=65001])),
    Unidos     = Table.Combine(List.Transform(Archivos[Content], Leer)),
    Tipos      = Table.TransformColumnTypes(Unidos,
                    {{"Fecha", type date}, {"Concepto", type text}, {"Monto", type number}}, "en-US"),
    SinTraspasos = Table.SelectRows(Tipos, each [Concepto] <> "Traspaso entre cuentas"),
    Clase      = Table.AddColumn(SinTraspasos, "Tipo", each
                    if List.Contains(Conocidos, [Concepto]) then "Conocido"
                    else if [Monto] >= 0 then "Cobro" else "Pago", type text),
    Suma       = (t as table, tipo as text) as number =>
                    List.Sum({0} & Table.SelectRows(t, each [Tipo] = tipo)[Monto]),
    PorDia     = Table.Group(Clase, {"Fecha"}, {
                    {"Cobros",          each Suma(_, "Cobro"),     type number},
                    {"PagosVariables",  each -Suma(_, "Pago"),     type number},
                    {"PagosConocidos",  each -Suma(_, "Conocido"), type number}
                 }),
    Orden      = Table.Sort(PorDia, {{"Fecha", Order.Ascending}})
in
    Orden
